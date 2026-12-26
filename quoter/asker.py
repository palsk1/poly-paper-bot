"""Ask-only test (Jan, 25 Dec 2026: "Ja bygg det"). Is there still money for US in the parlay round trips?

backtest/combomiss.md: some people buy a parlay from one pro and sell it to another pro 3 seconds later, for more.
The listener only shows trips somebody took. This program asks for the two prices itself, for about a week.

IT ONLY ASKS. It asks "what does this parlay cost?" and "what do you pay for the same number of shares?", writes both
answers down and lets them run out (an answer dies after 5 seconds). A trade needs a signed order sent to a second
address (".../accept"). There is no code here that signs anything or calls that address, and it holds no private key,
only an API login that can't move money by itself. selftest checks that this stays true.

Which parlays it asks about ("src"), taken from the listener's own day file on the same box:
  hot    somebody just made a round trip on it (is anything left?)
  cheap  somebody just bought it for 93c or less per $1 the legs are worth
  own    same recipe as a hot one ("team wins + under"), but on a game nobody was seen trading (chances others miss)
  plain  any other parlay just sold (what is normal?)
Each ask: BUY price for ASK dollars, then SELL price for exactly those shares. If the sale would pay more than the buy
cost (fees are inside both numbers), it waits until 3 s after the buy answer and asks the sell price once more.

Files: DATA_DIR/asker-YYYYMMDD.jsonl, sent hourly to the GitHub release `asker-data` (needs GITHUB_TOKEN). No wallet
address, no request numbers.

    python3 quoter/asker.py check       one buy and one sell question, answers in plain words (needs the login)
    python3 quoter/asker.py run         the test (service `asker`); stops asking by itself after ASK_DAYS
    python3 quoter/asker.py score [dir] the result so far (from a folder, or from the release)
    python3 quoter/asker.py selftest    offline
Login: ~/.asker.env from `python3 quoter/make_creds.py asker` (POLY_API_KEY, POLY_API_SECRET, POLY_API_PASSPHRASE,
POLY_SIGNER, POLY_MAKER, POLY_SIG_TYPE).
"""
import base64
import collections
import datetime as dt
import glob
import gzip
import hashlib
import hmac
import json
import os
import random
import re
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import quoter as Q  # noqa: E402

HOST = "https://combos-rfq-gateway-requester-api.polymarket.com"
PATH = "/v1/requester/rfq/requests"        # the only address this program ever posts to at Polymarket
TAG = "asker-data"
PER_MIN = 12           # Polymarket allows 15 questions a minute per account
SIZES = [10, 10, 10, 50]                   # dollars per buy question
AGAIN_S = 600          # the same parlay at most once in 10 minutes
FRESH_S = 1800         # leads older than this are dropped
RECHECK_S = 3.0        # the round trips in the log took about 3 seconds
CHEAP = 0.93
ASK_DAYS = float(os.environ.get("ASK_DAYS", "8"))
MIX = ["hot", "cheap", "own", "hot", "plain"]


def scrub(x):
    """No wallet address or long id may reach the public log."""
    return re.sub(r"0x[0-9a-fA-F]{10,}|[0-9a-f]{8}-[0-9a-f-]{20,}", "<id>", str(x))[:160]


# ---------------------------------------------------------------- asking
def login():
    need = ["POLY_API_KEY", "POLY_API_SECRET", "POLY_API_PASSPHRASE", "POLY_SIGNER", "POLY_MAKER", "POLY_SIG_TYPE"]
    miss = [k for k in need if not os.environ.get(k)]
    if miss:
        return None
    return {k: os.environ[k].strip() for k in need}


def load_env(p="~/.asker.env"):
    """The test's own login file wins over anything already set (the listener on this box has another login)."""
    p = os.path.expanduser(p)
    if os.path.exists(p):
        with open(p) as f:
            for ln in f:
                if "=" in ln:
                    a, b = ln.strip().split("=", 1)
                    os.environ[a] = b


def headers(c, method, path, body, ts):
    key = base64.urlsafe_b64decode(c["POLY_API_SECRET"] + "=" * (-len(c["POLY_API_SECRET"]) % 4))
    sig = base64.urlsafe_b64encode(hmac.new(key, f"{ts}{method}{path}{body}".encode(), hashlib.sha256).digest()).decode()
    return {"POLY_ADDRESS": c["POLY_SIGNER"], "POLY_API_KEY": c["POLY_API_KEY"], "POLY_PASSPHRASE": c["POLY_API_PASSPHRASE"],
            "POLY_TIMESTAMP": str(ts), "POLY_SIGNATURE": sig, "Content-Type": "application/json",
            "Accept": "application/json", "User-Agent": Q.UA}


def question(c, legs, direction, amount):
    """The body of one question. amount = dollars for BUY, shares for SELL."""
    typ = int(c["POLY_SIG_TYPE"])
    return {"signer_address": c["POLY_MAKER"] if typ == 3 else c["POLY_SIGNER"], "maker_address": c["POLY_MAKER"],
            "signature_type": typ, "leg_position_ids": [str(x) for x in legs], "direction": direction, "side": "YES",
            "requested_size": {"unit": "notional" if direction == "BUY" else "shares", "value_e6": str(int(round(amount * 1e6)))}}


def post(c, body):
    """(http status, answer). One try only: asking again could make a second question."""
    raw = json.dumps(body, separators=(",", ":"))
    req = urllib.request.Request(HOST + PATH, data=raw.encode(), method="POST",
                                 headers=headers(c, "POST", PATH, raw, int(time.time())))
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status, json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        txt = e.read().decode(errors="replace")
        try:
            return e.code, json.loads(txt)
        except ValueError:
            return e.code, {"code": f"HTTP {e.code}", "error": txt[:120]}
    except (OSError, ValueError) as e:
        return 0, {"code": "NO_ANSWER", "error": str(e)}


def read_answer(status, a, direction, t0, t1):
    """Keep only prices and times: {ms, ok, usd, sh, exp} or {ms, ok: False, why}."""
    out = {"ms": int((t1 - t0) * 1000), "ok": False}
    q = a.get("quote") if isinstance(a, dict) else None
    if status == 200 and q and a.get("status") == "AWAITING_REQUESTER_ACCEPTANCE":
        need, get = float(q["total_required_e6"]) / 1e6, float(q["net_receive_e6"]) / 1e6
        out.update(ok=True, usd=round(need if direction == "BUY" else get, 6), sh=round(get if direction == "BUY" else need, 6),
                   exp=a.get("expires_at"))
        return out
    err = a.get("error") if isinstance(a, dict) else None
    code = (err.get("code") if isinstance(err, dict) else None) or (a.get("code") if isinstance(a, dict) else None) or f"HTTP {status}"
    out["why"] = scrub(code)
    out["http"] = status
    msg = err.get("message") if isinstance(err, dict) else err
    if msg:
        out["msg"] = scrub(msg)
    return out


class Asker:
    def __init__(self, c, send=post, clock=time.time, sleep=time.sleep):
        self.c, self.send, self.clock, self.sleep = c, send, clock, sleep
        self.times = collections.deque()

    def wait_turn(self, n):
        """Room for n more questions in the last 60 seconds (a buy and its sells must not be split by the limit)."""
        while True:
            now = self.clock()
            while self.times and now - self.times[0] > 60:
                self.times.popleft()
            if len(self.times) + n <= PER_MIN:
                return
            self.sleep(max(0.2, 60.1 - (now - self.times[0])))

    def one(self, legs, direction, amount):
        t0 = self.clock()
        self.times.append(t0)
        st, a = self.send(self.c, question(self.c, legs, direction, amount))
        return read_answer(st, a, direction, t0, self.clock())

    def ask(self, legs, usd):
        """Buy price, sell price for the same shares, and the sell price again 3 s later when there is a gap."""
        self.wait_turn(3)
        out = {"usd": usd, "b": self.one(legs, "BUY", usd)}
        t_buy = self.clock()
        if not out["b"]["ok"] or out["b"]["sh"] <= 0:
            return out
        out["s"] = self.one(legs, "SELL", out["b"]["sh"])
        if out["s"]["ok"]:
            out["gap"] = round(out["s"]["usd"] - out["b"]["usd"], 6)
            if out["b"].get("exp"):
                out["left_ms"] = int(out["b"]["exp"] - self.clock() * 1000)     # buy answer still alive with both in hand?
            if out["gap"] > 0:
                self.sleep(max(0.0, RECHECK_S - (self.clock() - t_buy)))
                out["s2"] = self.one(legs, "SELL", out["b"]["sh"])
                if out["s2"]["ok"]:
                    out["gap2"] = round(out["s2"]["usd"] - out["b"]["usd"], 6)
        return out


# ---------------------------------------------------------------- which parlay to ask about
def games(legs):
    """{leg id: game}. Polymarket files one soccer game under several event ids ("Will Lions win" and "Lions vs. Bears:
    O/U 2.5"), so a game = the two team names + the start time, and "Will X win on ..." is matched to it by the team."""
    out, team = {}, {}
    for pid, lg in legs.items():
        m = re.match(r"(?:.*?: )?(.+?) vs\.? (.+?)(?: - |:|\(|$)", str(lg.get("title") or ""))
        if m and lg.get("start"):
            a, b = m.group(1).strip(), m.group(2).strip()
            out[pid] = f"{a} vs {b}|{lg['start']}"
            team[(a, lg["start"])] = team[(b, lg["start"])] = out[pid]
    for pid, lg in legs.items():
        m = re.match(r"Will (.+?) win\b", str(lg.get("title") or ""))
        if m and (m.group(1), lg.get("start")) in team:
            out[pid] = team[(m.group(1), lg["start"])]
    return out


def recipe(legs, gs):
    """What kind of same-game pair is this? (("moneyline", "team"), ("totals", "Under")); None if not one game."""
    if len(legs) != 2 or not all(legs) or not gs[0] or gs[0] != gs[1]:
        return None
    return tuple(sorted((str(x.get("kind")), side(x)) for x in legs))


def side(leg):
    o = str(leg.get("out") or "")
    return o if o in ("Yes", "No", "Over", "Under") else "team"


class Leads:
    """Reads the listener's day file as it grows and keeps the parlays worth asking about."""

    def __init__(self, d, cat=None, clock=time.time):
        self.d, self.cat, self.clock = os.path.expanduser(d), cat, clock
        self.file, self.pos = None, 0
        self.fair = collections.OrderedDict()       # request -> the legs multiplied
        self.buys = collections.defaultdict(list)   # combo -> [(t, shares)]
        self.q = {k: collections.OrderedDict() for k in ("hot", "cheap", "plain")}   # combo -> (t, legs)
        self.recipes = collections.OrderedDict()    # recipe -> t
        self.asked = {}
        self.traded = {}                            # game -> t: games somebody traded a parlay on
        self.game, self.game_of = {}, None          # leg id -> game, rebuilt when the catalog is new

    def poll(self):
        day = dt.datetime.fromtimestamp(self.clock(), dt.timezone.utc).strftime("%Y%m%d")
        p = os.path.join(self.d, f"quoter-{day}.jsonl")
        if not os.path.exists(p):
            return 0
        if p != self.file:
            # first look: only the newest part of the file, the rest is too old to ask about
            self.pos = max(0, os.path.getsize(p) - 3_000_000) if self.file is None else 0
            self.file = p
        n = 0
        with open(p, "rb") as f:
            f.seek(self.pos)
            for ln in f:
                if not ln.endswith(b"\n"):
                    break
                self.pos += len(ln)
                try:
                    n += self.line(json.loads(ln))
                except (ValueError, KeyError, TypeError):
                    continue
        self.trim()
        return n

    def line(self, x):
        if x.get("k") == "req":
            self.fair[x["rfq"]] = x.get("fair")
            while len(self.fair) > 5000:
                self.fair.popitem(last=False)
            return 0
        if x.get("k") != "trade" or x.get("side") != "YES" or not 2 <= len(x.get("legs") or []) <= 4:
            return 0
        t, price, sh = int(x["at"]) / 1000, float(x["price"]) / 1e6, float(x["size"]) / 1e6
        cid, legs = x["cid"], [str(v) for v in x["legs"]]
        self.map_games()
        rows = [self.cat.legs.get(v) for v in legs] if self.cat else []
        gs = [self.game.get(v) for v in legs]
        for g in gs:
            if g:
                self.traded[g] = t
        if x.get("dir") == "BUY":
            self.buys[cid].append((t, sh))
            fair = self.fair.get(x.get("rfq"))
            self.put("cheap" if fair and price <= CHEAP * fair else "plain", cid, t, legs)
        elif x.get("dir") == "SELL" and any(abs(t - bt) <= 10 and bs and abs(sh / bs - 1) <= 0.03 for bt, bs in self.buys.get(cid, [])):
            self.put("hot", cid, t, legs)
            r = recipe(rows, gs) if rows else None
            if r:
                self.recipes.pop(r, None)
                self.recipes[r] = t
        return 1

    def map_games(self):
        if self.cat and self.game_of is not self.cat.legs:
            self.game_of, self.game = self.cat.legs, games(self.cat.legs)

    def put(self, src, cid, t, legs):
        self.q[src].pop(cid, None)
        self.q[src][cid] = (t, legs)

    def trim(self):
        old = self.clock() - FRESH_S
        for d in self.q.values():
            for k in [k for k, v in d.items() if v[0] < old]:
                del d[k]
        for k in [k for k, v in self.buys.items() if v[-1][0] < old]:
            del self.buys[k]
        for k in [k for k, v in self.asked.items() if self.clock() - v > AGAIN_S]:
            del self.asked[k]
        for d, keep in ((self.recipes, 6 * 3600), (self.traded, 24 * 3600)):
            for k in [k for k, v in d.items() if self.clock() - v > keep]:
                del d[k]

    def own(self, rng=random):
        """A recipe that just worked for somebody, on another game of the next 24 h nobody was seen trading."""
        if not self.recipes or not self.cat or not self.cat.legs:
            return None
        rec = rng.choice(list(self.recipes)[-5:])
        self.map_games()
        by = collections.defaultdict(list)
        now = self.clock()
        for pid, g in self.game.items():
            lg = self.cat.legs[pid]
            if g not in self.traded and (str(lg.get("kind")), side(lg)) in rec:
                by[g].append((pid, lg))
        evs = list(by)
        rng.shuffle(evs)
        for ev in evs[:300]:
            st = start_ts(by[ev][0][1]["start"])
            if st is None or not now < st < now + 86400:
                continue
            a = [p for p, lg in by[ev] if (str(lg.get("kind")), side(lg)) == rec[0]]
            b = [p for p, lg in by[ev] if (str(lg.get("kind")), side(lg)) == rec[1]]
            if a and b:
                x, y = rng.choice(a), rng.choice(b)
                key = "own:" + "+".join(sorted((x, y)))
                if self.cat.legs[x]["cond"] != self.cat.legs[y]["cond"] and key not in self.asked:
                    return key, [x, y]
        return None

    def pick(self, src):
        """(key, legs, seconds since the trade that gave the tip) or None. Newest first."""
        if src == "own":
            o = self.own()
            if o:
                self.asked[o[0]] = self.clock()
                return o[0], o[1], None
            return None
        for cid in reversed(self.q[src]):
            if cid in self.asked or (src != "hot" and cid in self.q["hot"]):
                continue
            t, legs = self.q[src][cid]
            self.asked[cid] = self.clock()
            return cid, legs, round(self.clock() - t, 1)
        return None


def start_ts(s):
    try:
        s = str(s).strip().replace(" ", "T").replace("Z", "+00:00")
        s = re.sub(r"([+-]\d\d)$", r"\1:00", s)
        d = dt.datetime.fromisoformat(s)
        return (d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)).timestamp()
    except ValueError:
        return None


# ---------------------------------------------------------------- files
class Log:
    def __init__(self, d):
        self.d = os.path.expanduser(d)
        os.makedirs(self.d, exist_ok=True)

    def put(self, obj):
        obj.setdefault("t", int(time.time() * 1000))
        day = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d")
        with open(os.path.join(self.d, f"asker-{day}.jsonl"), "a") as f:
            f.write(json.dumps(obj, separators=(",", ":")) + "\n")


def upload(d, token):
    """Today's and yesterday's files to the release `asker-data` (its own release, so the box alarm for the listener
    keeps watching the listener alone)."""
    if not token:
        return "no GITHUB_TOKEN, kept on the box"
    h = {"Authorization": f"Bearer {token}", "X-GitHub-Api-Version": "2022-11-28"}
    api = f"https://api.github.com/repos/{Q.REPO}/releases"
    try:
        rel = Q.http("GET", f"{api}/tags/{TAG}", headers=h)
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
        rel = Q.http("POST", api, {"tag_name": TAG, "name": "Parlay ask-only test", "prerelease": True,
                                   "body": "Prices the ask-only test was offered (quoter/asker.py). Paper research, nothing bought."}, headers=h)
    have = {a["name"]: a["id"] for a in Q.http("GET", f"{api}/{rel['id']}/assets?per_page=100", headers=h)}
    n = 0
    for back in (1, 0):
        day = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=back)).strftime("%Y%m%d")
        src = os.path.join(os.path.expanduser(d), f"asker-{day}.jsonl")
        if not os.path.exists(src):
            continue
        name = os.path.basename(src) + ".gz"
        with open(src, "rb") as f:
            data = gzip.compress(f.read())
        if name in have:
            Q.http("DELETE", f"{api}/assets/{have[name]}", headers=h)
        req = urllib.request.Request(f"https://uploads.github.com/repos/{Q.REPO}/releases/{rel['id']}/assets?name={name}", data=data,
                                     method="POST", headers={**h, "Content-Type": "application/gzip", "User-Agent": Q.UA})
        urllib.request.urlopen(req, timeout=120).read()
        n += 1
    return f"uploaded {n} files"


# ---------------------------------------------------------------- the test
FATAL = {"UNAUTHENTICATED", "ADDRESS_MISMATCH", "INVALID_IDENTITY", "UNSUPPORTED_REQUESTER_SIGNATURE_TYPE"}


def first_start(d):
    """When the test began (kept over restarts), so it ends by itself."""
    p = os.path.join(os.path.expanduser(d), "started")
    if not os.path.exists(p):
        with open(p, "w") as f:
            f.write(str(int(time.time())))
    with open(p) as f:
        return int(f.read())


def run():
    d = os.environ.get("DATA_DIR", "~/asker-data")
    log = Log(d)
    c = login()
    if not c:
        print("No login yet. Run:  ~/qenv/bin/python ~/poly-paper-bot/quoter/make_creds.py asker", flush=True)
        while True:              # stay up quietly: a crash loop would make the auto-update think new code is broken
            time.sleep(3600)
    began, cat = first_start(d), Q.Catalog()
    leads, asker = Leads(os.environ.get("LISTEN_DIR", "~/quoter-data"), cat), Asker(c)
    log.put({"k": "note", "what": "start"})
    last_up, last_cat, turn, sizes, count, bad = time.time() - 3000, 0.0, 0, 0, collections.Counter(), 0
    while True:
        try:
            if time.time() - last_up > 3600:
                last_up = time.time()
                print(dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), dict(count), upload(d, os.environ.get("GITHUB_TOKEN")), flush=True)
            if time.time() - began > ASK_DAYS * 86400:
                time.sleep(600)
                continue
            if time.time() - last_cat > 3600:
                last_cat = time.time() - 3000      # a failed read is tried again in 10 minutes
                cat.refresh()
                last_cat = time.time()
            leads.poll()
            got = None
            for i in range(len(MIX)):              # take turns; an empty kind gives its turn to the next
                src = MIX[(turn + i) % len(MIX)]
                got = leads.pick(src)
                if got:
                    turn += i + 1
                    break
            if not got:
                time.sleep(5)
                continue
            key, legs, age = got
            sizes += 1
            r = asker.ask(legs, SIZES[sizes % len(SIZES)])
            names = [f"{(cat.legs.get(v) or {}).get('title')}: {(cat.legs.get(v) or {}).get('out')}" for v in legs]
            log.put({"k": "ask", "src": src, "age": age, "cid": hashlib.sha1(key.encode()).hexdigest()[:12], "n": len(legs), "names": names, **r})
            count["asked"] += 1
            count["both prices"] += "gap" in r
            count["gap"] += r.get("gap", 0) > 0
            count["gap still there"] += r.get("gap2", 0) > 0
            why = r["b"].get("why")
            bad = bad + 1 if why in FATAL else 0
            if why == "RATE_LIMITED" or bad >= 3:
                log.put({"k": "note", "what": "pause", "why": why})
                print("pausing 10 min:", why, r["b"].get("msg"), flush=True)
                time.sleep(600)
        except Exception as e:  # noqa: BLE001  one bad answer must not end the test
            log.put({"k": "note", "what": "error", "err": scrub(e)})
            print("error, going on in 30 s:", scrub(e), flush=True)
            time.sleep(30)


def check():
    """For Jan, once: does the login work, and do we get both prices?"""
    c = login()
    if not c:
        sys.exit("No login found. Run:  ~/qenv/bin/python ~/poly-paper-bot/quoter/make_creds.py asker")
    leads = Leads(os.environ.get("LISTEN_DIR", "~/quoter-data"))
    leads.poll()
    a = Asker(c)
    for _ in range(4):
        got = leads.pick("hot") or leads.pick("plain") or leads.pick("cheap")
        if not got:
            sys.exit("The listener has written no fresh parlay in the last 30 minutes. Is it running?  systemctl is-active quoter")
        r = a.ask(got[1], 10)
        b, s = r["b"], r.get("s")
        if b["ok"] and s and s["ok"]:
            print(f"IT WORKS. Buy price: ${b['usd']:.2f} for {b['sh']:.2f} shares. Sell price for the same shares: ${s['usd']:.2f}. "
                  "Nothing was bought.")
            return
        print("Buy answer:", "ok" if b["ok"] else f"{b.get('why')} {b.get('msg', '')}",
              "" if s is None else "| Sell answer: " + ("ok" if s["ok"] else f"{s.get('why')} {s.get('msg', '')}"))
        if b.get("why") in FATAL:
            break
    print("NOT WORKING YET. Send Claude the lines above (they hold no secrets).")
    sys.exit(1)


# ---------------------------------------------------------------- the result
def read_lines(d=None):
    if d:
        for p in sorted(glob.glob(os.path.join(os.path.expanduser(d), "asker-*.jsonl*"))):
            with (gzip.open(p, "rt") if p.endswith(".gz") else open(p)) as f:
                yield from (json.loads(ln) for ln in f)
        return
    rel = Q.http("GET", f"https://api.github.com/repos/{Q.REPO}/releases/tags/{TAG}")
    for a in sorted(rel["assets"], key=lambda a: a["name"]):
        with urllib.request.urlopen(urllib.request.Request(a["browser_download_url"], headers={"User-Agent": Q.UA}), timeout=120) as r:
            yield from (json.loads(ln) for ln in gzip.decompress(r.read()).decode().splitlines())


def tally(lines):
    """Per kind of tip and per day. kept = what a real trader would have had: bought when both prices showed a gap, sold at
    the price 3 s later (also when that had become a loss). stuck = no buyer 3 s later: the whole stake is counted as at risk."""
    src, day, why = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter), collections.Counter()
    for x in lines:
        if x.get("k") != "ask":
            continue
        for c in (src[x["src"]], day[time.strftime("%d %b", time.gmtime(x["t"] / 1000))]):
            c["asked"] += 1
            if "gap" not in x:
                continue
            c["both"] += 1
            if x["gap"] > 0:
                c["gap"] += 1
                c["shown"] += x["gap"]
                c["alive"] += x.get("left_ms", 0) > 0
                c.setdefault("each", []).append(x["gap2"] if "gap2" in x else -x["b"]["usd"] / 2)
                if "gap2" in x:
                    c["kept"] += x["gap2"]
                    c["lost"] += x["gap2"] <= 0
                else:
                    c["stuck"] += 1
                    c["stuck_usd"] += x["b"]["usd"]
        for k in ("b", "s", "s2"):
            if k in x and not x[k]["ok"]:
                why[f"{'buy' if k == 'b' else 'sell'}: {x[k].get('why')}"] += 1
    return src, day, why


def score(d=None):
    src, day, why = tally(read_lines(d))
    for title, T in (("tip", src), ("day", day)):
        print(f"{title:7s} asked  both prices  gap  still a buy price then  $ shown  $ kept 3 s later  worse  no buyer ($ stuck)")
        for k, c in T.items():
            print(f"{k:7s} {c['asked']:5d} {c['both']:12d} {c['gap']:4d} {c['alive']:23d} {c['shown']:8.2f} {c['kept']:18.2f} {c['lost']:6d} "
                  f"{c['stuck']:5d} (${c['stuck_usd']:.0f})")
    n = len(day) or 1
    net = sorted(x for c in src.values() for x in c.get("each", []))
    print(f"kept minus half of what got stuck: ${sum(net):.2f}, ${sum(net) / n:.2f} a day; without the best 5: ${sum(net[:-5]):.2f}")
    print("no price because:", dict(why.most_common(8)))


# ---------------------------------------------------------------- offline test
def selftest():
    import tempfile
    # 1. it can't trade: one address only, nothing that signs an order
    with open(os.path.abspath(__file__)) as f:
        code = f.read().split("# ---------------------------------------------------------------- offline test")[0].split('"""', 2)[2]
    for word in ("/acc" + "ept", "eth_" + "account", "sign_" + "typed", "PRIV" + "ATE", "signed_" + "order", "py_" + "clob"):
        assert word not in code, f"{word} must never be in the ask-only program"
    assert code.count("HOST +") == 1 and PATH.endswith("/requests")
    # 2. the login signature, against a value worked out by hand with hmac
    c = {"POLY_API_KEY": "k", "POLY_API_SECRET": base64.urlsafe_b64encode(b"secret").decode(), "POLY_API_PASSPHRASE": "p",
         "POLY_SIGNER": "0xS", "POLY_MAKER": "0xM", "POLY_SIG_TYPE": "3"}
    want = base64.urlsafe_b64encode(hmac.new(b"secret", b"5POST/x{}", hashlib.sha256).digest()).decode()
    assert headers(c, "POST", "/x", "{}", 5)["POLY_SIGNATURE"] == want
    assert question(c, [1, 2], "BUY", 10)["signer_address"] == "0xM"
    assert question({**c, "POLY_SIG_TYPE": "1"}, [1, 2], "SELL", 1.5)["requested_size"] == {"unit": "shares", "value_e6": "1500000"}
    # 3. one round of questions with a fake Polymarket and a fake clock
    now, sent = [1000.0], []

    def clock():
        return now[0]

    def nap(s):
        now[0] += s

    def fake(sells):
        def send(_, body):
            now[0] += 0.5
            sent.append(body["direction"])
            if body["direction"] == "BUY":
                q = {"total_required_e6": "10000000", "net_receive_e6": "40000000"}
            else:
                v = sells.pop(0)
                if v is None:
                    return 200, {"status": "FAILED", "error": {"code": "NO_QUOTES", "message": "no quotes for 0x" + "a" * 40}}
                q = {"total_required_e6": body["requested_size"]["value_e6"], "net_receive_e6": str(int(v * 1e6))}
            return 200, {"status": "AWAITING_REQUESTER_ACCEPTANCE", "expires_at": int((now[0] + 5) * 1000), "quote": q}
        return send
    r1 = Asker(c, fake([10.4, 10.3]), clock, nap).ask([1, 2], 10)
    assert r1["gap"] == 0.4 and r1["gap2"] == 0.3 and r1["left_ms"] > 0 and sent == ["BUY", "SELL", "SELL"]
    r2 = Asker(c, fake([9.9]), clock, nap).ask([1, 2], 10)
    assert r2["gap"] == -0.1 and "s2" not in r2
    r3 = Asker(c, fake([10.4, None]), clock, nap).ask([1, 2], 10)
    assert "gap2" not in r3 and r3["s2"]["why"] == "NO_QUOTES" and "aaaa" not in json.dumps(r3)
    # 4. never more than PER_MIN questions in any 60 seconds
    a, t = Asker(c, fake([9.0] * 60), clock, nap), []
    for _ in range(20):
        a.ask([1, 2], 10)
        t += list(a.times)[-2:]
    t = sorted(set(t))
    assert max(sum(1 for y in t if x <= y < x + 60) for x in t) <= PER_MIN
    # 5. leads from the listener's file
    d = tempfile.mkdtemp()
    now[0] = 1798200000.0
    day = dt.datetime.fromtimestamp(now[0], dt.timezone.utc).strftime("%Y%m%d")

    def tr(rfq, cid, dr, price, sh, at, legs):
        return {"k": "trade", "rfq": rfq, "cid": cid, "dir": dr, "side": "YES", "price": str(int(price * 1e6)), "size": str(int(sh * 1e6)),
                "at": int((now[0] + at) * 1000), "legs": legs}
    rows = [{"k": "req", "rfq": "r1", "fair": 0.30}, tr("r1", "A", "BUY", .25, 10, -60, ["1", "2"]), tr("r2", "A", "SELL", .28, 10, -57, ["1", "2"]),
            {"k": "req", "rfq": "r3", "fair": 0.30}, tr("r3", "B", "BUY", .26, 10, -50, ["1", "4"]), tr("r4", "C", "BUY", .3, 10, -40, ["3", "4"]),
            tr("r5", "D", "BUY", .3, 10, -9000, ["3", "4"])]
    with open(os.path.join(d, f"quoter-{day}.jsonl"), "w") as f:
        f.write("".join(json.dumps(x) + "\n" for x in rows) + '{"k":"trade","half a li')
    start = dt.datetime.fromtimestamp(now[0] + 3600, dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S+00")
    cat = Q.Catalog()
    for pid, ev, kind, out in (("1", "g1", "moneyline", "Lions"), ("2", "g1", "totals", "Under"), ("3", "g2", "moneyline", "Bears"), ("4", "g2", "totals", "Over"),
                               ("5", "g3", "moneyline", "Cats"), ("6", "g3", "totals", "Under"), ("7", "g3", "totals", "Over")):
        cat.legs[pid] = {"cond": "c" + pid, "event": ev, "kind": kind, "out": out, "start": start,
                         "title": f"Will {out} win on 2026-12-25?" if kind == "moneyline" else {"g1": "Lions vs. Dogs", "g2": "Bears vs. Owls", "g3": "Cats vs. Hens"}[ev] + ": O/U 2.5"}
    L = Leads(d, cat, clock)
    L.poll()
    assert L.pick("hot")[0] == "A" and L.pick("hot") is None, "asked once, then rests"
    assert L.pick("cheap")[0] == "B" and L.pick("plain")[0] == "C" and L.pick("plain") is None, "the old one is dropped"
    k = L.pick("own")
    assert sorted(k[1]) == ["5", "6"], "same recipe on the one game nobody traded"
    # 6. the score
    ls = [{"k": "ask", "src": "hot", "t": now[0] * 1000, **r} for r in (r1, r2, r3)]
    s = tally(ls)[0]["hot"]
    assert (s["asked"], s["both"], s["gap"], s["stuck"]) == (3, 3, 2, 1) and abs(s["kept"] - 0.3) < 1e-9 and s["stuck_usd"] == 10
    assert s["each"] == [0.3, -5.0]
    with open(os.path.join(d, "asker-20261225.jsonl"), "w") as f:
        f.write("".join(json.dumps(x) + "\n" for x in ls))
    score(d)
    print("asker selftest ok")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "score":
        score(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd in ("run", "check", "selftest"):
        if cmd != "selftest":
            load_env()
        {"run": run, "check": check, "selftest": selftest}[cmd]()
    else:
        sys.exit(__doc__)
