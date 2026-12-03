"""Paper combo quoter (Jan said "go", 2026-11-11). Runs on Jan's own server, never in GitHub Actions.

LISTEN ONLY. It connects to Polymarket's combo request feed as a quoter, prices every request from the live books of
its legs, writes down what it WOULD have quoted, and later sees the price the winning pro really traded at. It never
sends a quote: there is no code here that signs or sends anything, and it never sees a private key (only the CLOB API
key/secret/passphrase, which can't move money without a signature). Paper only (CLAUDE.md hard rules 1-2).

Files it writes (one JSON line each, in DATA_DIR, a new file every UTC day):
  {"k":"req", ...}    a combo request that really sold, with the legs, their books and our would-be quotes (one per
                      rule). Priced requests wait in memory for HOLD_S seconds and are written only if a trade for
                      them arrives: written in full they filled the 400 MB day file by about 02:00 UTC (15 Nov), so
                      from then on every day's sales went unscored.
  {"k":"trade", ...}  a trade broadcast: the price the winning maker really got
  {"k":"note", ...}   start, catalog refresh, errors, latency
Every hour the day files are uploaded to the GitHub release `quoter-data` (needs GITHUB_TOKEN with Contents
read/write on palsk1/poly-paper-bot only). `python3 combos.py qscore` scores them.

Run:  python3 quoter.py run        (normally via systemd, see quoter/README.md)
      python3 quoter.py selftest   (offline, no network)
      python3 quoter.py catalog    (prints how many combo legs it knows)
Env:  POLY_API_KEY, POLY_API_SECRET, POLY_API_PASSPHRASE, POLY_SIGNER, POLY_MAKER, POLY_SIG_TYPE (from make_creds.py),
      GITHUB_TOKEN (optional, for uploads), DATA_DIR (default ~/quoter-data)
"""
import asyncio
import collections
import datetime as dt
import gzip
import json
import os
import shutil
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

WS = "wss://combos-rfq-gateway-quoter.polymarket.com/ws/rfq"
RFQ = "https://combos-rfq-api.polymarket.com"
GAMMA = "https://gamma-api.polymarket.com"
CLOB = "https://clob.polymarket.com"
REPO = "palsk1/poly-paper-bot"
TAG = "quoter-data"
UA = "poly-paper-bot quoter (paper research)"

# The rules, written down before the first live request (see backtest/PROTOCOL.md "combo_house").
# Each would-be quote = legs multiplied (live middle price) x (1 + markup). Only BUY requests (users buying the parlay).
RULES = {
    "main": {"markup": 0.05, "min_legs": 2, "max_legs": 4, "same_game": False, "min_fair": 0.0},
    "m3": {"markup": 0.03, "min_legs": 2, "max_legs": 4, "same_game": False, "min_fair": 0.0},
    "all5": {"markup": 0.05, "min_legs": 2, "max_legs": 50, "same_game": True, "min_fair": 0.0},
}
MAX_SPREAD = 0.10      # a leg whose book is wider than 10c (or empty) has no trustworthy middle price: no quote
MAX_QUOTE = 0.97
BATCH_S = 0.3        # price waiting requests every 0.3 s, in one go
BOOK_TTL = 3.0       # reuse a leg's book for 3 s (popular legs repeat across many requests)
MAX_BOOK_CALLS = 4   # at most 4 /books calls (400 tokens) per batch
MAX_PRICE_LEGS = 6   # requests with more legs are only counted
WATCH_S = 15.0       # keep watching a leg's price this long after a request named it (the buyer has 10 s to say yes)
WATCH_EVERY = 1.0    # seconds between watch reads
WATCH_CALLS = int(os.environ.get("WATCH_CALLS", "1"))   # /books calls (100 legs each) per watch read; 0 = watcher off
HOLD_S = 600         # a priced request waits this long in memory for its trade (trades come 6-50 s after, 15 Nov)
SILENCE_S = 120      # no message for 2 minutes = the connection is dead, reconnect
PAGE_PAUSE = 0.5     # seconds between catalog pages (Polymarket said 429 'too many requests' at full speed)


def now_ms():
    return int(time.time() * 1000)


def http(method, url, body=None, headers=None, timeout=20):
    data = json.dumps(body).encode() if body is not None else None
    h = {"User-Agent": UA, "Accept": "application/json"}
    if data is not None:
        h["Content-Type"] = "application/json"
    h.update(headers or {})
    for i in range(6):
        req = urllib.request.Request(url, data=data, headers=h, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                raw = r.read()
            return json.loads(raw.decode()) if raw else None
        except urllib.error.HTTPError as e:
            # 429 = "slow down", 5xx = their hiccup: wait (as long as they ask, else 2, 4, 8, 16, 32 s) and try again
            if (e.code == 429 or e.code >= 500) and i < 5:
                wait = fnum(e.headers.get("Retry-After"), None) if e.headers else None
                time.sleep(min(max(wait or 0, 2 ** (i + 1)), 120))
                continue
            raise


def http_fast(method, url, body=None, headers=None):
    """One try, short timeout: a book that comes back late is no use for a 0.4 s quote."""
    h = {"User-Agent": UA, "Accept": "application/json", "Content-Type": "application/json"}
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None, headers=h, method=method)
    with urllib.request.urlopen(req, timeout=5) as r:
        raw = r.read()
    return json.loads(raw.decode()) if raw else None


def fnum(x, d=None):
    try:
        return float(x)
    except (TypeError, ValueError):
        return d


# ---------------------------------------------------------------- catalog: combo leg -> market, CLOB token, game
class Catalog:
    """position id (a combo leg) -> {cond, oi, title, token, event, start, kind}. Refreshed every 10 minutes."""

    def __init__(self):
        self.legs = {}
        self.t = 0

    def refresh(self, fetch=http):
        legs, cur, markets = {}, None, []
        for _ in range(400):
            q = {"limit": 100}
            if cur:
                q["cursor"] = cur
            res = fetch("GET", f"{RFQ}/v1/rfq/combo-markets?" + urllib.parse.urlencode(q))
            markets += res.get("markets") or []
            cur = res.get("next_cursor")
            if not cur:
                break
            time.sleep(PAGE_PAUSE)
        gm = {}
        conds = [m["condition_id"] for m in markets if m.get("condition_id")]
        for i in range(0, len(conds), 50):
            q = urllib.parse.urlencode([("condition_ids", c) for c in conds[i:i + 50]] + [("limit", 100)])
            try:
                for g in fetch("GET", f"{GAMMA}/markets?{q}") or []:
                    gm[(g.get("conditionId") or "").lower()] = g
            except Exception as e:  # noqa: BLE001
                print("gamma batch failed:", e)
            time.sleep(PAGE_PAUSE)
        for m in markets:
            g = gm.get((m.get("condition_id") or "").lower()) or {}
            toks = g.get("clobTokenIds")
            if isinstance(toks, str):
                try:
                    toks = json.loads(toks)
                except ValueError:
                    toks = []
            evs = g.get("events") or [{}]
            for oi, pid in enumerate(m.get("position_ids") or []):
                legs[str(pid)] = {"cond": m.get("condition_id"), "oi": oi, "title": m.get("title"),
                                  "out": (m.get("outcomes") or [None, None])[oi] if oi < len(m.get("outcomes") or []) else None,
                                  "token": toks[oi] if toks and oi < len(toks) else None,
                                  "event": str(evs[0].get("id")) if evs and evs[0].get("id") else m.get("slug"),
                                  "start": g.get("gameStartTime"), "kind": g.get("sportsMarketType"),
                                  "tags": (m.get("tags") or [])[:4]}
        if legs:
            self.legs, self.t = legs, time.time()
        return len(markets), len(legs), sum(1 for v in legs.values() if v["token"])


# ---------------------------------------------------------------- pricing
def books(tokens, fetch=http):
    """{token: (best bid, best ask, bid size, ask size)} from one batch call."""
    out = {}
    res = fetch("POST", f"{CLOB}/books", [{"token_id": t} for t in tokens]) or []
    for b in res:
        bids = [(fnum(x.get("price"), 0), fnum(x.get("size"), 0)) for x in b.get("bids") or []]
        asks = [(fnum(x.get("price"), 1), fnum(x.get("size"), 0)) for x in b.get("asks") or []]
        bb = max(bids, default=(None, 0))
        ba = min(asks, default=(None, 0))
        out[b.get("asset_id")] = (bb[0], ba[0], bb[1], ba[1])
    return out


def price_request(legs, bk):
    """legs: catalog rows; bk: books. Returns dict with fair (mids multiplied), ask product, flags, or a skip reason."""
    fair, askp, mids = 1.0, 1.0, []
    for lg in legs:
        b = bk.get(lg.get("token"))
        if not b or b[0] is None or b[1] is None:
            return {"skip": "no book"}
        bid, ask = b[0], b[1]
        if ask - bid > MAX_SPREAD or ask <= bid:
            return {"skip": f"wide book {bid:.3f}/{ask:.3f}"}
        mid = (bid + ask) / 2
        if mid >= 0.985 or mid <= 0.015:
            return {"skip": "leg already decided"}
        mids.append(round(mid, 4))
        fair *= mid
        askp *= ask
    evs = [lg.get("event") for lg in legs]
    return {"fair": round(fair, 6), "askp": round(askp, 6), "mids": mids, "same_game": len(set(evs)) < len(evs)}


def would_quote(p, n_legs, direction):
    """Our would-be quote under every rule (None = this rule doesn't quote)."""
    out = {}
    for name, r in RULES.items():
        q = None
        if direction == "BUY" and "fair" in p and r["min_legs"] <= n_legs <= r["max_legs"] \
                and (r["same_game"] or not p["same_game"]) and p["fair"] >= r["min_fair"]:
            q = round(p["fair"] * (1 + r["markup"]), 6)
            if q >= MAX_QUOTE:
                q = None
        out[name] = q
    return out


# ---------------------------------------------------------------- log files + upload
class Log:
    def __init__(self, d):
        self.d = os.path.expanduser(d)
        os.makedirs(self.d, exist_ok=True)

    def path(self, day=None):
        return os.path.join(self.d, f"quoter-{day or dt.datetime.now(dt.timezone.utc).strftime('%Y%m%d')}.jsonl")

    MAX_DAY_BYTES = 400 * 2 ** 20     # a full day file stops taking request lines (the disk is only 20 GB)

    def put(self, obj):
        obj.setdefault("t", now_ms())
        path = self.path()
        if obj.get("k") == "req" and os.path.exists(path) and os.path.getsize(path) > self.MAX_DAY_BYTES:
            return
        with open(path, "a") as f:
            f.write(json.dumps(obj, separators=(",", ":")) + "\n")


def upload_all(log, token):
    """gzip every day file and put it on the release `quoter-data` (replacing the old copy)."""
    if not token:
        return "no GITHUB_TOKEN, kept local"
    h = {"Authorization": f"Bearer {token}", "X-GitHub-Api-Version": "2022-11-28"}
    try:
        rel = http("GET", f"https://api.github.com/repos/{REPO}/releases/tags/{TAG}", headers=h)
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
        rel = http("POST", f"https://api.github.com/repos/{REPO}/releases", {
            "tag_name": TAG, "name": "Paper combo quoter logs", "prerelease": True,
            "body": "What the paper combo quoter saw and would have quoted (quoter/quoter.py). Paper research data only."}, headers=h)
    have = {a["name"]: a["id"] for a in http("GET", f"https://api.github.com/repos/{REPO}/releases/{rel['id']}/assets?per_page=100", headers=h)}
    n = 0
    recent = {(dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=d)).strftime("%Y%m%d") for d in (0, 1)}
    for fn in sorted(os.listdir(log.d)):
        if not fn.endswith(".jsonl"):
            continue
        day = fn[len("quoter-"):len("quoter-") + 8]
        if day < (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=10)).strftime("%Y%m%d"):
            os.remove(os.path.join(log.d, fn))       # older than 10 days: already on GitHub, free the disk
            continue
        if day not in recent and (fn + ".gz") in have:
            continue
        src = os.path.join(log.d, fn)
        gz = src + ".gz"
        with open(src, "rb") as a, gzip.open(gz, "wb") as b:
            shutil.copyfileobj(a, b)
        name = fn + ".gz"
        if name in have:
            http("DELETE", f"https://api.github.com/repos/{REPO}/releases/assets/{have[name]}", headers=h)
        data = open(gz, "rb").read()
        req = urllib.request.Request(f"https://uploads.github.com/repos/{REPO}/releases/{rel['id']}/assets?name={name}",
                                     data=data, method="POST", headers={**h, "Content-Type": "application/gzip", "User-Agent": UA})
        urllib.request.urlopen(req, timeout=300).read()
        os.remove(gz)
        n += 1
    return f"uploaded {n} files"


# ---------------------------------------------------------------- the loop
def creds():
    need = ["POLY_API_KEY", "POLY_API_SECRET", "POLY_API_PASSPHRASE", "POLY_SIGNER", "POLY_MAKER", "POLY_SIG_TYPE"]
    miss = [k for k in need if not os.environ.get(k)]
    if miss:
        sys.exit(f"missing settings: {', '.join(miss)} (run make_creds.py, see quoter/README.md)")
    return {"type": "auth",
            "auth": {"apiKey": os.environ["POLY_API_KEY"], "secret": os.environ["POLY_API_SECRET"],
                     "passphrase": os.environ["POLY_API_PASSPHRASE"]},
            "identity": {"signer_address": os.environ["POLY_SIGNER"], "maker_address": os.environ["POLY_MAKER"],
                         "signature_type": int(os.environ["POLY_SIG_TYPE"])}}


class Pricer:
    """Polymarket sends ~100 requests a second (11 Nov), so requests are priced in batches: every BATCH_S seconds,
    one /books call per 100 leg tokens not already fetched in the last BOOK_TTL seconds. Requests nobody could quote
    under our rules (not a buy, a leg we don't know, too many legs) are only counted. Log lines are short."""

    def __init__(self, cat, log):
        self.cat, self.log = cat, log
        self.pending = collections.deque(maxlen=5000)
        self.cache = {}                    # token -> (time, (bid, ask, bid size, ask size))
        self.counts = collections.Counter()
        self.seen_tokens = set()           # tokens whose title etc. are already in today's file
        self.day = None
        self.held = collections.OrderedDict()     # rfq -> (seconds, log line): priced, waiting for a trade
        self.traded = collections.OrderedDict()   # rfq -> seconds: trades that came before their request was priced
        self.recheck = collections.deque(maxlen=2000)  # (rfq, leg tokens): sold requests whose legs we read again
        self.hist = {}                     # token -> deque of (ms, mid): every price we read for a leg, last ~60 reads
        self.wanted = {}                   # token -> seconds: when a priced request last named this leg
        self.watched = 0.0                 # seconds: last watch read

    @staticmethod
    def _trim(d):
        """Drop entries older than HOLD_S (oldest first; values are seconds or (seconds, line))."""
        old = time.time() - HOLD_S
        while d:
            v = next(iter(d.values()))
            if (v[0] if isinstance(v, tuple) else v) >= old:
                break
            d.popitem(last=False)

    def hold(self, line):
        """Keep a priced request until its trade shows up; only sold requests are written to the day file."""
        rfq = line.get("rfq")
        if rfq in self.traded:
            self.traded.pop(rfq)
            self.log.put(line)
            self.counts["written, sold"] += 1
            self.recheck.append((rfq, line.get("tokens") or [], line.get("seen")))
            return
        self.held[rfq] = (time.time(), line)
        self._trim(self.held)

    def sold(self, rfq):
        """A trade for this request was broadcast: write the request (if we priced it) before the trade line."""
        v = self.held.pop(rfq, None)
        if v:
            self.log.put(v[1])
            self.counts["written, sold"] += 1
            self.recheck.append((rfq, v[1].get("tokens") or [], v[1].get("seen")))
        else:
            self.traded[rfq] = time.time()
            self._trim(self.traded)

    def add(self, msg):
        self.counts["heard"] += 1
        ids = [str(x) for x in msg.get("leg_position_ids") or []]
        if msg.get("direction") != "BUY":
            self.counts["not a buy"] += 1
            return
        if not 2 <= len(ids) <= MAX_PRICE_LEGS:
            self.counts[f"legs {len(ids)}"] += 1
            return
        legs = [self.cat.legs.get(i) for i in ids]
        if any(lg is None or not lg.get("token") for lg in legs):
            self.counts["leg not in catalog"] += 1
            return
        if len(self.pending) == self.pending.maxlen:
            self.counts["dropped, too busy"] += 1
        self.pending.append((now_ms(), msg, ids, legs))

    def leg_notes(self, legs):
        day = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d")
        if day != self.day:
            self.day, self.seen_tokens = day, set()
        new = {lg["token"]: {"title": lg["title"], "out": lg["out"], "event": lg["event"], "kind": lg["kind"], "start": lg["start"]}
               for lg in legs if lg["token"] not in self.seen_tokens}
        if new:
            self.seen_tokens |= set(new)
            self.log.put({"k": "legs", "legs": new})

    def note_mids(self, got):
        """Remember every middle price we read, so a sale can be written with the price path of its legs."""
        t = now_ms()
        for tok, b in got.items():
            if b and b[0] is not None and b[1] is not None:
                h = self.hist.get(tok)
                if h is None:
                    h = self.hist[tok] = collections.deque(maxlen=60)
                h.append((t, round((b[0] + b[1]) / 2, 4)))

    def path(self, toks, since_ms):
        """Per leg: [[ms, mid], ...] read from since_ms on, plus the last read before it."""
        out = []
        for tok in toks:
            h = list(self.hist.get(tok) or [])
            before = [x for x in h if x[0] < since_ms][-1:]
            out.append([[x[0], x[1]] for x in before + [x for x in h if x[0] >= since_ms]])
        return out

    async def watch(self, loop):
        """Jan, 3 Dec: "I want best possible data". A real house may cancel a quote before the buyer accepts. To see
        how many stale sales such a pull would catch, keep reading the legs of freshly priced requests about once a
        second for WATCH_S (the stalest first, at most WATCH_CALLS x 100 legs a read). These reads only feed the
        price paths (`hist`), never the pricing cache, so the would-be quotes are exactly what they were before."""
        now = time.time()
        if WATCH_CALLS <= 0 or now - self.watched < WATCH_EVERY:
            return
        self.watched = now
        for tok in [k for k, v in self.wanted.items() if now - v > WATCH_S]:
            del self.wanted[tok]
        if len(self.hist) > 20000:
            self.hist = {k: v for k, v in self.hist.items() if k in self.wanted}
        last = lambda tok: (self.hist[tok][-1][0] / 1000) if self.hist.get(tok) else 0.0
        need = sorted((k for k in self.wanted if now - last(k) >= WATCH_EVERY), key=last)[:100 * WATCH_CALLS]
        for i in range(0, len(need), 100):
            try:
                self.note_mids(await loop.run_in_executor(None, books, need[i:i + 100], http_fast))
                self.counts["watch reads"] += 1
            except Exception:  # noqa: BLE001
                self.counts["watch failed"] += 1
                return

    async def after_sale(self, loop):
        """Jan, 25 Nov: "do we need more testing?". Polymarket gives a 'last look' (a second to cancel) only to big
        makers, so a new house is bound by every accepted quote even if the legs moved in the buyer's 10 seconds.
        When a sale is heard, read its legs' books again (fresh, no cache) and write their mids as an 'after' line,
        so the scoring can see how often the price had moved against us by the time the buyer said yes."""
        if not self.recheck:
            return
        batch, toks = [], set()
        while self.recheck and len(toks) < 100:
            rfq, tk, seen = self.recheck.popleft()
            batch.append((rfq, tk, seen))
            toks |= set(tk)
        try:
            got = await loop.run_in_executor(None, books, sorted(toks)[:100], http_fast)
        except Exception:  # noqa: BLE001
            self.counts["after books failed"] += 1
            return
        self.note_mids(got)
        t = now_ms()
        for rfq, tk, seen in batch:
            mids = []
            for tok in tk:
                b = got.get(tok)
                mids.append(round((b[0] + b[1]) / 2, 4) if b and b[0] is not None and b[1] is not None else None)
            line = {"k": "after", "rfq": rfq, "mids": mids, "read": t}
            if seen:
                line["path"] = self.path(tk, int(seen))     # each leg's prices from our quote to the sale
            self.log.put(line)
            self.counts["after written"] += 1

    async def loop(self, loop):
        while True:
            await asyncio.sleep(BATCH_S)
            await self.after_sale(loop)
            await self.watch(loop)
            if not self.pending:
                continue
            batch = list(self.pending)
            self.pending.clear()
            t = now_ms()
            live = [x for x in batch if not x[1].get("submission_deadline") or int(x[1]["submission_deadline"]) > t]
            self.counts["too late"] += len(batch) - len(live)
            need = sorted({lg["token"] for x in live for lg in x[3]
                           if lg["token"] not in self.cache or time.time() - self.cache[lg["token"]][0] > BOOK_TTL})
            for i in range(0, min(len(need), 100 * MAX_BOOK_CALLS), 100):
                try:
                    got = await loop.run_in_executor(None, books, need[i:i + 100], http_fast)
                    now = time.time()
                    for tok, bk in got.items():
                        self.cache[tok] = (now, bk)
                    self.note_mids(got)
                except Exception as e:  # noqa: BLE001
                    self.counts["books failed"] += 1
                    self.counts["last error: " + str(e)[:60]] = 1
                    await asyncio.sleep(2)
                    break
            if len(self.cache) > 20000:
                old = time.time() - 60
                self.cache = {k: v for k, v in self.cache.items() if v[0] > old}
            for seen, msg, ids, legs in live:
                bk = {lg["token"]: self.cache[lg["token"]][1] for lg in legs if lg["token"] in self.cache}
                p = price_request(legs, bk)
                if "skip" in p:
                    self.counts[p["skip"].split(" ")[0]] += 1
                    continue
                q = would_quote(p, len(legs), "BUY")
                if not any(v is not None for v in q.values()):
                    self.counts["no rule fits"] += 1
                    continue
                priced = now_ms()
                dl = msg.get("submission_deadline")
                self.counts["priced"] += 1
                self.leg_notes(legs)
                for lg in legs:
                    self.wanted[lg["token"]] = time.time()
                self.hold({"k": "req", "rfq": msg.get("rfq_id"), "cid": msg.get("condition_id"),
                              "size": (msg.get("requested_size") or {}).get("value_e6"), "deadline": dl,
                              "legs": len(ids), "tokens": [lg["token"] for lg in legs], "mids": p["mids"],
                              "fair": p["fair"], "same_game": p["same_game"], "quotes": q, "seen": seen, "priced": priced,
                              "in_time": bool(dl) and priced <= int(dl)})


async def handle_request(msg, cat, log, loop):
    """Old one-at-a-time path, kept for the offline test only."""
    ids = [str(x) for x in msg.get("leg_position_ids") or []]
    legs = [cat.legs.get(i) for i in ids]
    if any(lg is None or not lg.get("token") for lg in legs):
        return
    bk = await loop.run_in_executor(None, books, [lg["token"] for lg in legs])
    p = price_request(legs, bk)
    log.put({"k": "req", "rfq": msg.get("rfq_id"), **p, "quotes": would_quote(p, len(legs), msg.get("direction"))})


async def run():
    import websockets   # pip install websockets
    log = Log(os.environ.get("DATA_DIR", "~/quoter-data"))
    cat = Catalog()
    loop = asyncio.get_running_loop()
    log.put({"k": "note", "what": "start", "rules": RULES})

    async def catalog_loop():
        # in the background, so a slow or refused catalog never stops us listening; legs not known yet are logged as such
        while True:
            try:
                n = await loop.run_in_executor(None, cat.refresh)
                log.put({"k": "note", "what": "catalog", "catalog": n})
                print(dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "catalog (markets, legs, legs with prices):", n, flush=True)
                await asyncio.sleep(600)
            except Exception as e:  # noqa: BLE001
                log.put({"k": "note", "what": "catalog failed", "err": str(e)})
                print("catalog failed, trying again in 2 min:", e, flush=True)
                await asyncio.sleep(120)

    asyncio.create_task(catalog_loop())
    pricer = Pricer(cat, log)
    asyncio.create_task(pricer.loop(loop))
    last_up = time.time() - 3300   # first upload ~5 min after start, then hourly
    auth = creds()
    tried = set()
    backoff = 2
    down_since = None
    while True:
        try:
            async with websockets.connect(WS, ping_interval=None, max_size=2 ** 22) as ws:
                counts = {"req": 0, "trade": 0, "other": 0}

                async def dispatch(msg):
                    typ = msg.get("type")
                    if typ == "RFQ_REQUEST":
                        counts["req"] += 1
                        if counts["req"] <= 3:
                            print("request heard:", msg.get("rfq_id"), len(msg.get("leg_position_ids") or []), "legs", flush=True)
                        pricer.add(msg)
                    elif typ == "RFQ_TRADE":
                        counts["trade"] += 1
                        if counts["trade"] <= 2:
                            print("trade heard:", json.dumps(msg)[:600], flush=True)
                        pricer.sold(msg.get("rfq_id"))
                        log.put({"k": "trade", "rfq": msg.get("rfq_id"), "cid": msg.get("condition_id"),
                                 "dir": msg.get("direction"), "side": msg.get("side"), "price": msg.get("price_e6"),
                                 "size": msg.get("size_e6"), "at": msg.get("executed_at"), "legs": msg.get("leg_position_ids")})
                    elif typ == "RFQ_UNMET_DEMAND_SUMMARY":
                        # every 30 s: requests nobody quoted. Thousands each time, so keep a short summary, not the list
                        rs = msg.get("rfqs") or []
                        log.put({"k": "unmet", "window": msg.get("window_ms"), "total": msg.get("total_unfilled"),
                                 "listed": len(rs),
                                 "reasons": dict(collections.Counter(str(r.get("reason")) for r in rs)),
                                 "dirs": dict(collections.Counter(f"{r.get('direction')}/{r.get('side')}" for r in rs)),
                                 "legs": dict(collections.Counter(str(len(r.get("leg_position_ids") or [])) for r in rs)),
                                 "keys": sorted({k for r in rs[:50] for k in r}),
                                 "sample": [{k: v for k, v in r.items()} for r in rs[:5]]})
                    elif str(typ).lower() == "ping":
                        await ws.send(json.dumps({**msg, "type": "pong"}))   # if they ping in text, answer in text
                    else:
                        counts["other"] += 1
                        if counts["other"] <= 5:
                            print("other message:", json.dumps(msg)[:300], flush=True)
                        log.put({"k": "note", "what": "msg", "msg": msg})

                await ws.send(json.dumps(auth))
                # requests can arrive before the login answer: handle them, and wait up to 30 s for the answer itself
                ok, t_end = None, time.time() + 30
                while ok is None and time.time() < t_end:
                    msg = json.loads(await asyncio.wait_for(ws.recv(), max(1, t_end - time.time())))
                    if msg.get("type") == "auth":
                        ok = msg
                    else:
                        await dispatch(msg)
                ok = ok or {}
                log.put({"k": "note", "what": "auth", "ok": ok.get("success"), "sig": auth["identity"]["signature_type"],
                         "err": ok.get("error") or ok.get("message")})
                print("login:", ok, "wallet type", auth["identity"]["signature_type"], flush=True)
                if not ok.get("success"):
                    # a wrong wallet type is the usual cause: try the next one (0 plain, 1 email login, 2 browser wallet, 3 deposit)
                    tried.add(auth["identity"]["signature_type"])
                    left = [x for x in (0, 3, 2, 1) if x not in tried]
                    if left:
                        auth["identity"]["signature_type"] = left[0]
                        continue
                    tried.clear()
                    await asyncio.sleep(300)
                    continue
                backoff = 2
                down_since = None
                last_note = time.time()
                last_msg = time.time()
                while True:
                    try:
                        raw = await asyncio.wait_for(ws.recv(), 60)
                    except asyncio.TimeoutError:
                        raw = None
                    if raw:
                        last_msg = time.time()
                        await dispatch(json.loads(raw))
                    elif time.time() - last_msg > SILENCE_S:
                        # Polymarket sends many messages a second: silence means a dead line (seen 11 Nov), so reconnect
                        raise ConnectionError(f"no message for {SILENCE_S} s")
                    if time.time() - last_note > 600:
                        last_note = time.time()
                        log.put({"k": "note", "what": "counts", "counts": dict(counts), "pricer": dict(pricer.counts)})
                        print(dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "last 10 min:", counts,
                              "priced", pricer.counts.get("priced", 0), "of", pricer.counts.get("heard", 0), flush=True)
                        pricer.counts.clear()
                        for k in counts:
                            counts[k] = 0
                    if time.time() - last_up > 3600:
                        last_up = time.time()
                        try:
                            r = await loop.run_in_executor(None, upload_all, log, os.environ.get("GITHUB_TOKEN"))
                            print("upload:", r, flush=True)
                        except Exception as e:  # noqa: BLE001
                            log.put({"k": "note", "what": "upload failed", "err": str(e)})
                            print("upload failed:", e, flush=True)
        except Exception as e:  # noqa: BLE001
            log.put({"k": "note", "what": "disconnected", "err": f"{type(e).__name__}: {e}"})
            print("disconnected:", e, flush=True)
            down_since = down_since or time.time()
            if time.time() - down_since > 600:
                sys.exit("no working connection for 10 minutes, exiting so the service restarts fresh")
            await asyncio.sleep(backoff)
            backoff = min(backoff * 2, 120)


# ---------------------------------------------------------------- offline check
async def _watch_once(pr):
    await pr.watch(asyncio.get_running_loop())


async def _after_once(pr):
    await pr.after_sale(asyncio.get_running_loop())


def selftest():
    import tempfile
    cat = Catalog()

    def fake(method, url, body=None, headers=None):
        if "combo-markets" in url:
            return {"markets": [
                {"condition_id": "0xa", "position_ids": ["1", "2"], "title": "A vs B", "outcomes": ["A", "B"], "slug": "a-b"},
                {"condition_id": "0xb", "position_ids": ["3", "4"], "title": "C vs D", "outcomes": ["C", "D"], "slug": "c-d"},
                {"condition_id": "0xc", "position_ids": ["5", "6"], "title": "A vs B O/U", "outcomes": ["Over", "Under"], "slug": "a-b-ou"}],
                "next_cursor": None}
        if "gamma" in url:
            return [{"conditionId": "0xa", "clobTokenIds": '["ta","tb"]', "events": [{"id": 1}]},
                    {"conditionId": "0xb", "clobTokenIds": '["tc","td"]', "events": [{"id": 2}]},
                    {"conditionId": "0xc", "clobTokenIds": '["to","tu"]', "events": [{"id": 1}]}]
        if url.endswith("/books"):
            px = {"ta": (0.59, 0.61), "tc": (0.49, 0.51), "to": (0.40, 0.60), "tb": (0.39, 0.41)}
            return [{"asset_id": t["token_id"], "bids": [{"price": str(px[t["token_id"]][0]), "size": "100"}],
                     "asks": [{"price": str(px[t["token_id"]][1]), "size": "100"}]} for t in body if t["token_id"] in px]
        raise AssertionError(url)

    assert cat.refresh(fake) == (3, 6, 6)
    a, c, o = cat.legs["1"], cat.legs["3"], cat.legs["5"]
    assert a["token"] == "ta" and cat.legs["2"]["token"] == "tb" and a["event"] == "1"
    p = price_request([a, c], books(["ta", "tc"], fake))
    assert abs(p["fair"] - 0.30) < 1e-9 and not p["same_game"], p
    q = would_quote(p, 2, "BUY")
    assert abs(q["main"] - 0.315) < 1e-9 and abs(q["m3"] - 0.309) < 1e-9 and q["all5"] == q["main"], q
    assert would_quote(p, 2, "SELL") == {k: None for k in RULES}
    p2 = price_request([a, o], books(["ta", "to"], fake))       # 20c wide book: no trustworthy price
    assert p2.get("skip", "").startswith("wide"), p2
    p3 = price_request([a, cat.legs["2"]], books(["ta", "tb"], fake))   # same game: main skips, all5 quotes
    q3 = would_quote(p3, 2, "BUY")
    assert p3["same_game"] and q3["main"] is None and q3["all5"] is not None, (p3, q3)
    assert would_quote(p, 5, "BUY")["main"] is None and would_quote(p, 5, "BUY")["all5"] is not None
    d = tempfile.mkdtemp()
    lg = Log(d)
    lg.put({"k": "note"})
    assert os.path.exists(lg.path())
    assert "kept local" in upload_all(lg, None)
    # only requests that really sold reach the day file, whichever comes first (request priced or trade heard)
    pr = Pricer(cat, lg)
    base = os.path.getsize(lg.path())
    pr.hold({"k": "req", "rfq": "r1"})
    pr.hold({"k": "req", "rfq": "r2"})
    assert os.path.getsize(lg.path()) == base, "unsold requests must not be written"
    pr.sold("r1")
    pr.sold("r3")
    pr.hold({"k": "req", "rfq": "r3"})
    got = [json.loads(x).get("rfq") for x in open(lg.path())][1:]
    assert got == ["r1", "r3"] and "r2" in pr.held and not pr.traded, got
    # after a sale, the legs are read again and written as an 'after' line
    pr.recheck.clear()
    pr.hold({"k": "req", "rfq": "r4", "tokens": ["ta", "tc"]})
    pr.sold("r4")
    real_fast = globals()["http_fast"]
    globals()["http_fast"] = fake
    try:
        asyncio.run(_after_once(pr))
    finally:
        globals()["http_fast"] = real_fast
    aft = [json.loads(x) for x in open(lg.path()) if '"after"' in x]
    assert aft and aft[-1]["rfq"] == "r4" and aft[-1]["mids"] == [0.6, 0.5], aft
    # the watcher: legs named by a fresh request are read again, and a sale is written with each leg's price path
    pr.hist.clear()
    pr.wanted = {"ta": time.time(), "tc": time.time(), "old": time.time() - 99}
    pr.hold({"k": "req", "rfq": "r5", "tokens": ["ta", "tc"], "seen": now_ms() - 5000})
    globals()["http_fast"] = fake
    before = dict(pr.cache)
    try:
        asyncio.run(_watch_once(pr))
        assert pr.cache == before and pr.counts["watch reads"] == 1, "watch reads must not touch the pricing cache"
        pr.sold("r5")
        asyncio.run(_after_once(pr))
    finally:
        globals()["http_fast"] = real_fast
    aft = [json.loads(x) for x in open(lg.path()) if '"after"' in x][-1]
    assert "old" not in pr.wanted and aft["rfq"] == "r5" and len(aft["path"]) == 2, aft
    assert [len(x) for x in aft["path"]] == [2, 2] and aft["path"][0][0][1] == 0.6, aft
    src = open(__file__).read()
    assert "RFQ_QUOTE" not in src.replace('"RFQ_QUOTE" not in', ""), "listen only: never send quotes"
    print("quoter selftest ok")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "selftest"
    if cmd == "run":
        asyncio.run(run())
    elif cmd == "upload":   # by hand: python3 quoter.py upload (with the settings file loaded)
        print(upload_all(Log(os.environ.get("DATA_DIR", "~/quoter-data")), os.environ.get("GITHUB_TOKEN")))
    elif cmd == "catalog":
        print(Catalog().refresh())
    else:
        selftest()
