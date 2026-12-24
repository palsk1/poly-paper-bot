"""Copy test for one wallet, as fast as a small bot can be (Jan, 24 Dec 2026: "Go"). LISTEN ONLY: no key, no orders.

The question: ZaiZoiBele (backtest/topwallets.md) really is good at live soccer, but the price moves within seconds of his
bets. If a bot hears about a bet as early as possible, is there anything left to buy?

How it hears a bet: every Polymarket fill is written on the Polygon blockchain with the wallet's address in it. Free public
nodes push those lines the moment a block is out (three nodes at once, the first one counts). Polymarket's own list of a
wallet's bets is 4-18 s behind (race on 24 Dec), so it is not used.

What it writes (one JSON line each, times in ms as this box heard them):
    fill   a fill of the wallet: token, side, price, dollars, block time, which node, `m` = when the same trade showed up
           (without a name) on Polymarket's live trade feed, if that market was already being followed
    pre    the same trade seen earlier, still waiting to get into a block (only some can be seen)
    sig    a bet worth copying: $100+ bought on one side within 5 s, at most one per side per 5 minutes (the same
           definition as the history test, topwallets.py `deep`)
    bk     the offers on that side (best 6 prices with sizes, best bid) at every change, from the sig until 90 s after
    mk     what the token is: slug, outcome, fee, the site's own delay for live sports bets, game start

    python3 quoter/copywatch.py run                          always on (service `copywatch`, quoter/copy_setup.sh)
    python3 quoter/copywatch.py watch 5 [0xaddr,...|busy]    a few minutes on the screen (probe cpw_watch_5)
    python3 quoter/copywatch.py selftest                     offline
Scoring is in copyscore.py (repo root), once a day. Logs go to the GitHub release `copy-data` every half hour.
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
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import speedcheck as sc  # noqa: E402  (its log writer and web helper)

WALLETS = {"ZaiZoiBele": "0xc23dc0eca9e1c2e293de8911b9ac254f0bcd82c8"}
NODES = ["wss://polygon-bor-rpc.publicnode.com", "wss://polygon.drpc.org", "wss://polygon.gateway.tenderly.co"]
PENDING_NODE = NODES[0]
ORDER_FILLED = "0xd543adfd945773f1a62f74f0ee55a5e3b9b1a28262980ba90b1a89f2ea84d8ee"   # OrderFilled(orderHash, maker, taker, ...)
TAG = "copy-data"
SIG_USD, CLIP_MS, REST_MS = 100.0, 5_000, 300_000     # the history test's definition of one bet
RECORD_MS, KEEP_MS = 90_000, 1_800_000
LEVELS = 6
now_ms = sc.now_ms


class Log(sc.Log):
    def path(self, day=None):
        return os.path.join(self.d, f"copy-{day or dt.datetime.now(dt.timezone.utc).strftime('%Y%m%d')}.jsonl")


def upload_all(log, token):
    """today's and yesterday's day files, gzipped, to the release `copy-data`; local files older than 14 days are removed"""
    log.flush()
    if not token:
        return "no GITHUB_TOKEN, kept local"
    api = f"https://api.github.com/repos/{sc.REPO}/releases"
    h = {"Authorization": f"Bearer {token}", "X-GitHub-Api-Version": "2022-11-28"}
    try:
        rel = sc.http("GET", f"{api}/tags/{TAG}", headers=h)
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
        rel = sc.http("POST", api, {"tag_name": TAG, "name": "Copy test logs", "prerelease": True,
                                    "body": "Public Polymarket trades of one wallet and the offers left after them "
                                            "(quoter/copywatch.py). Paper research data only."}, headers=h)
    have = {a["name"]: a["id"] for p in (1, 2, 3) for a in sc.http("GET", f"{api}/{rel['id']}/assets?per_page=100&page={p}", headers=h)}
    today, n = dt.datetime.now(dt.timezone.utc), 0
    day = lambda d: (today - dt.timedelta(days=d)).strftime("%Y%m%d")
    for fn in sorted(os.listdir(log.d)):
        if not (fn.startswith("copy-") and fn.endswith(".jsonl")):
            continue
        src, name = os.path.join(log.d, fn), fn + ".gz"
        if fn[5:13] < day(14):
            os.remove(src)
            continue
        if fn[5:13] not in (day(0), day(1)) and name in have:
            continue
        with open(src, "rb") as a, gzip.open(src + ".gz", "wb") as b:
            shutil.copyfileobj(a, b)
        with open(src + ".gz", "rb") as f:
            data = f.read()
        os.remove(src + ".gz")
        if name in have:
            sc.http("DELETE", f"{api}/assets/{have[name]}", headers=h)
        req = urllib.request.Request(f"https://uploads.github.com/repos/{sc.REPO}/releases/{rel['id']}/assets?name={name}", data=data,
                                     method="POST", headers={**h, "Content-Type": "application/gzip", "User-Agent": sc.UA})
        urllib.request.urlopen(req, timeout=300).read()
        n += 1
    return f"uploaded {n} files"


def words(hexdata):
    d = hexdata[2:] if hexdata.startswith("0x") else hexdata
    return [d[i:i + 64] for i in range(0, len(d) - 63, 64)]


def parse_fill(x):
    """an OrderFilled line seen from its maker (= the wallet whose order it is): (wallet, side, token, usd, shares, took)"""
    tp = x.get("topics") or []
    w = [int(v, 16) for v in words(x.get("data") or "0x")]
    if len(tp) != 4 or tp[0] != ORDER_FILLED or len(w) < 4 or w[0] not in (0, 1) or x.get("removed"):
        return None
    usd, sh = (w[2], w[3]) if w[0] == 0 else (w[3], w[2])
    if not usd or not sh:
        return None
    # in the line of the order that was in a hurry, the other side is the exchange itself
    return "0x" + tp[2][-40:], "BUY" if w[0] == 0 else "SELL", str(w[1]), usd / 1e6, sh / 1e6, tp[3][-40:] == x["address"][2:].lower()


def parse_pending(inp, wallets):
    """orders of our wallets inside a waiting settlement: [(wallet, side, token)]. An order is written as
    maker, signer, token, amount given, amount wanted, side: look for the wallet and check that what follows fits."""
    d, out = inp.lower(), []
    for a in wallets:                                        # the orders sit in a packed block, not on whole 32-byte steps
        i = d.find("0" * 24 + a[2:])
        while i >= 0:
            w = words("0x" + d[i:i + 6 * 64])
            if len(w) == 6:
                tok, give, want, side = (int(q, 16) for q in w[2:])
                if tok > 2 ** 200 and 0 < give < 2 ** 60 and 0 < want < 2 ** 60 and side in (0, 1):
                    out.append((a, "BUY" if side == 0 else "SELL", str(tok)))
            i = d.find("0" * 24 + a[2:], i + 64)
    return out


class Watch:
    def __init__(self, log, wallets, say=None):
        self.log, self.say = log, say or (lambda *a: None)
        self.w = {a.lower(): n for n, a in wallets.items()}
        self.seen = {}                                       # (tx, line number) -> first heard
        self.pre = {}                                        # tx -> first heard while waiting
        self.clip = collections.defaultdict(list)            # (wallet, token) -> [(ms, usd, shares)]
        self.last_sig = {}
        self.lv, self.until, self.keep, self.top = {}, {}, {}, {}
        self.trades = collections.defaultdict(lambda: collections.deque(maxlen=400))
        self.add, self.loop, self.mk = [], None, {}
        self.n = collections.Counter()

    # ---- the wallet's fills
    def follow(self, tok, r):
        new = tok not in self.keep
        self.keep[tok] = r + KEEP_MS
        if new:
            self.lv.setdefault(tok, None)
            self.add.append(tok)
            if self.loop:
                self.loop.run_in_executor(None, self.cold, tok)

    def fill(self, x, node, r):
        key = (x.get("transactionHash"), x.get("logIndex"))
        if key in self.seen:
            return None
        f = parse_fill(x)
        if not f or f[0] not in self.w:
            return None
        self.seen[key] = r
        a, side, tok, usd, sh, took = f
        self.follow(tok, r)
        m = next((t for t, s, p in reversed(self.trades[tok]) if r - 20_000 < t and abs(s - sh) < 0.02 * sh + 0.01), None)
        bt = int(x["blockTimestamp"], 16) * 1000 if x.get("blockTimestamp") else None
        self.n["fills"] += 1
        self.log.put({"k": "fill", "r": r, "w": self.w[a], "t": tok, "sd": side, "p": round(usd / sh, 4), "u": round(usd, 2),
                      "tk": int(took), "bt": bt, "nd": node, "m": m, "pr": self.pre.get(x["transactionHash"]), "tx": x["transactionHash"]})
        if side != "BUY":
            return None
        c = self.clip[(a, tok)]
        c[:] = [q for q in c if q[0] > r - CLIP_MS] + [(r, usd, sh)]
        u, s = sum(q[1] for q in c), sum(q[2] for q in c)
        if u < SIG_USD or r - self.last_sig.get((a, tok), -REST_MS) < REST_MS:
            return None
        self.last_sig[(a, tok)] = r
        self.n["sigs"] += 1
        warm = self.lv.get(tok) is not None
        sig = {"k": "sig", "r": r, "w": self.w[a], "t": tok, "p": round(u / s, 4), "u": round(u, 2), "tk": int(took), "bt": bt,
               "m": m, "pr": self.pre.get(x["transactionHash"]), "warm": int(warm)}
        self.log.put(dict(sig))
        self.until[tok] = r + RECORD_MS
        self.top.pop(tok, None)
        self.emit(tok, r)
        self.say("SIG", sig)
        return sig

    def dbg(self, x):
        if self.n["pending ours"] > 3:
            return
        d = (x.get("input") or "").lower()
        i = next((d.find(a[2:]) for a in self.w if a[2:] in d), 24)
        self.say("DBG", i, parse_pending(d, self.w), [v.lstrip("0")[:44] for v in words("0x" + d[i - 24:i + 700])])

    def waiting(self, tx, inp, r):
        if tx in self.pre:
            return
        for a, side, tok in parse_pending(inp, self.w):
            self.pre[tx] = r
            self.n["pre"] += 1
            self.log.put({"k": "pre", "r": r, "w": self.w[a], "t": tok, "sd": side, "tx": tx})
            self.follow(tok, r)
            if side == "BUY":           # start writing the offers down already, in case it is a bet worth copying
                self.until[tok] = max(self.until.get(tok, 0), r + 10_000)
                self.emit(tok, r)

    # ---- the offers
    def emit(self, tok, r):
        lv = self.lv.get(tok)
        if not lv or r > self.until.get(tok, 0):
            return
        top = ([[p, round(lv["a"][p], 2)] for p in sorted(lv["a"])[:LEVELS]], max(lv["b"]) if lv["b"] else None)
        if self.top.get(tok) != top:
            self.top[tok] = top
            self.log.put({"k": "bk", "r": r, "t": tok, "a": top[0], "b": top[1]})

    def snapshot(self, tok, m, r):
        side = lambda k: {float(q["price"]): float(q["size"]) for q in m.get(k) or []}
        self.lv[tok] = {"a": side("asks"), "b": side("bids")}
        self.emit(tok, r)

    def book_msg(self, raw, r):
        try:
            msgs = json.loads(raw)
        except ValueError:
            return
        for m in msgs if isinstance(msgs, list) else [msgs]:
            et, t = m.get("event_type"), str(m.get("asset_id"))
            if et == "book" and t in self.keep:
                self.snapshot(t, m, r)
            elif et == "price_change":
                touched = set()
                for c in m.get("price_changes") or m.get("changes") or []:
                    t = str(c.get("asset_id") or m.get("asset_id"))
                    lv = self.lv.get(t)
                    if lv is None:
                        continue
                    s, p, z = lv["b" if str(c.get("side")).upper() == "BUY" else "a"], float(c["price"]), float(c["size"])
                    s.pop(p, None) if z <= 0 else s.__setitem__(p, z)
                    touched.add(t)
                for t in touched:
                    self.emit(t, r)
            elif et == "last_trade_price" and t in self.keep:
                self.trades[t].append((r, float(m.get("size") or 0), float(m.get("price") or 0)))

    def cold(self, tok):
        """first time we meet this token: read its offers and what it is (own thread, so nothing else waits)"""
        try:
            m = sc.http("GET", f"{sc.CLOB}/book?token_id={tok}", timeout=8)
            if self.lv.get(tok) is None:
                self.snapshot(tok, m, now_ms())
        except Exception as e:  # noqa: BLE001
            self.log.put({"k": "note", "what": "book not read", "t": tok, "err": str(e)[:150]})
        self.market(tok)

    def market(self, tok):
        try:
            q = (sc.http("GET", f"{sc.GAMMA}/markets?clob_token_ids={tok}") or [{}])[0]
            toks = json.loads(q.get("clobTokenIds") or "[]")
            fs = q.get("feeSchedule") or {}
            self.mk[tok] = o = {"k": "mk", "t": tok, "s": q.get("slug"), "o": toks.index(tok) if tok in toks else None,
                                "ev": ((q.get("events") or [{}])[0]).get("slug"), "q": q.get("question"), "start": q.get("gameStartTime"),
                                "fee": fs.get("rate") if q.get("feesEnabled", True) else 0,
                                "delay": q.get("secondsDelay", q.get("seconds_delay"))}
            self.log.put(dict(o))
            self.say("MK", o)
        except Exception as e:  # noqa: BLE001
            self.log.put({"k": "note", "what": "market not read", "t": tok, "err": str(e)[:150]})

    def tidy(self):
        r = now_ms()
        for t in [t for t, k in self.keep.items() if k < r]:
            for d in (self.keep, self.lv, self.until, self.top, self.trades, self.mk):
                d.pop(t, None)
        for d in (self.seen, self.pre):
            for k in [k for k, v in d.items() if v < r - 600_000]:
                d.pop(k)
        for d in (self.clip,):
            for k in [k for k, v in d.items() if not v or v[-1][0] < r - 600_000]:
                d.pop(k)

    # ---- the feeds
    async def node(self, ws_lib, url, wait=3):
        nm, pads = url.split("/")[2], ["0x" + "0" * 24 + a[2:] for a in self.w]
        while True:
            try:
                async with ws_lib.connect(url, max_size=2 ** 24) as ws:
                    for i, p in enumerate((["logs", {"topics": [ORDER_FILLED, None, pads]}], ["newHeads"])):
                        await ws.send(json.dumps({"jsonrpc": "2.0", "id": i + 1, "method": "eth_subscribe", "params": p}))
                    while True:                                   # blocks come every 2 s: 20 s of silence = a dead line
                        m = json.loads(await asyncio.wait_for(ws.recv(), 20))
                        r = now_ms()
                        if "error" in m:
                            raise RuntimeError(str(m["error"])[:120])
                        x = (m.get("params") or {}).get("result")
                        if not isinstance(x, dict):
                            continue
                        wait = 3
                        if "topics" in x:
                            self.fill(x, nm, r)
                        else:
                            self.n[nm] += 1
            except Exception as e:  # noqa: BLE001
                self.log.put({"k": "note", "what": f"{nm} disconnected", "err": f"{type(e).__name__}: {e}"[:200]})
            await asyncio.sleep(wait)
            wait = min(wait * 2, 300)

    async def pending(self, ws_lib, url, wait=3):
        keys = [a[2:] for a in self.w]
        while True:
            try:
                async with ws_lib.connect(url, max_size=2 ** 24) as ws:
                    await ws.send(json.dumps({"jsonrpc": "2.0", "id": 1, "method": "eth_subscribe", "params": ["newPendingTransactions", True]}))
                    while True:
                        raw = await asyncio.wait_for(ws.recv(), 60)
                        r = now_ms()
                        self.n["pending seen"] += 1
                        if any(k in raw for k in keys):           # cheap text look first; only ours are unpacked
                            x = json.loads(raw)["params"]["result"]
                            self.n["pending ours"] += 1
                            self.dbg(x)
                            self.waiting(x["hash"], x.get("input") or "0x", r)
                        wait = 3
            except Exception as e:  # noqa: BLE001
                self.log.put({"k": "note", "what": "pending feed disconnected", "err": f"{type(e).__name__}: {e}"[:200]})
            await asyncio.sleep(wait)
            wait = min(wait * 2, 300)

    async def books(self, ws_lib):
        while True:
            self.add.clear()
            subs = list(self.keep)
            if not subs:
                await asyncio.sleep(0.05)
                continue
            try:
                async with ws_lib.connect(sc.PM_WS, ping_interval=None, max_size=2 ** 23) as ws:
                    await ws.send(json.dumps({"assets_ids": subs, "type": "market"}))
                    ping = time.time()
                    while self.keep:
                        if self.add:
                            new = [self.add.pop() for _ in range(len(self.add))]
                            await ws.send(json.dumps({"assets_ids": new, "operation": "subscribe"}))
                        try:
                            raw = await asyncio.wait_for(ws.recv(), 0.05)
                            if raw != "PONG":
                                self.book_msg(raw, now_ms())
                        except asyncio.TimeoutError:
                            pass
                        if time.time() - ping > 9:
                            await ws.send("PING")
                            ping = time.time()
            except Exception as e:  # noqa: BLE001
                self.log.put({"k": "note", "what": "offers feed disconnected", "err": f"{type(e).__name__}: {e}"[:200]})
                for t in self.lv:                                # don't trust old offers after a gap
                    self.lv[t] = None
                await asyncio.sleep(1)

    def start(self, ws_lib):
        self.loop = asyncio.get_running_loop()
        return [asyncio.create_task(c) for c in [self.node(ws_lib, u) for u in NODES]
                + [self.pending(ws_lib, PENDING_NODE), self.books(ws_lib)]]


async def run():
    import websockets
    log = Log(os.environ.get("COPY_DIR", "~/copy-data"))
    w = Watch(log, WALLETS)
    log.put({"k": "note", "what": "start"})
    print("copywatch: listening (no key, no orders)", flush=True)
    tasks = w.start(websockets)
    last_up, tick = time.time() - 1500, 0
    while True:
        await asyncio.sleep(60)
        if any(t.done() for t in tasks):                         # none of them ever ends by itself: let systemd restart us
            raise SystemExit("a feed stopped")
        w.tidy()
        tick += 1
        if tick % 10 == 0:                                       # proof of life, also on days without bets
            log.put({"k": "ok", "n": dict(w.n), "following": len(w.keep)})
        log.flush()
        if time.time() - last_up > 1800:
            last_up = time.time()
            try:
                print("upload:", await w.loop.run_in_executor(None, upload_all, log, os.environ.get("GITHUB_TOKEN")), flush=True)
            except Exception as e:  # noqa: BLE001
                log.put({"k": "note", "what": "upload failed", "err": str(e)[:200]})
                print("upload failed:", e, flush=True)


async def watch(mins, who=None):
    """a few minutes on the screen, to check the feeds; `busy` = whoever trades sports the most right now"""
    import tempfile
    import websockets
    ws = dict(WALLETS)
    if who and who != "busy":
        ws = {a[:8]: a for a in who.split(",")}
    elif who:
        c = collections.Counter()
        for _ in range(6):                                        # the newest 200 trades of the whole site, a few times
            q = sc.http("GET", "https://data-api.polymarket.com/v2/trades?limit=200") or {}
            time.sleep(2)
            for x in q.get("data", []):
                if "updown" not in str(x.get("slug")):
                    c[str(x.get("proxy_wallet")).lower()] += float(x.get("size") or 0) * float(x.get("price") or 0)
        ws = {a[:8]: a for a, _ in c.most_common(12)}
    d = tempfile.mkdtemp(prefix="copyw_")
    log = Log(d)
    w = Watch(log, ws, say=lambda *a: print(*a, flush=True) if w.n["sigs"] < 15 else None)
    w.start(websockets)
    await asyncio.sleep(float(mins) * 60)
    log.flush()
    print("counts", dict(w.n), "following", len(w.keep))
    L = [json.loads(x) for fn in os.listdir(d) for x in open(os.path.join(d, fn))]
    print("lines", dict(collections.Counter(x["k"] for x in L)))
    for x in [x for x in L if x["k"] == "note"][:12]:
        print(x)
    med = lambda v: f"{sorted(v)[len(v) // 2]} ms (n={len(v)})" if v else "none"
    f = [x for x in L if x["k"] == "fill"]
    print("fill heard after its block time:", med([x["r"] - x["bt"] for x in f if x["bt"]]))
    print("fill heard after the nameless trade feed showed it:", med([x["r"] - x["m"] for x in f if x["m"]]))
    print("waiting line heard before the fill:", med([x["r"] - x["pr"] for x in f if x["pr"]]), "of", len(f))
    print("first node:", collections.Counter(x["nd"] for x in f))
    for s in [x for x in L if x["k"] == "sig"][:12]:
        b = [x for x in L if x["k"] == "bk" and x["t"] == s["t"] and x["r"] <= s["r"] + 90_000]
        at = lambda d: next((x["a"][:2] for x in reversed(b) if x["r"] <= s["r"] + d), None)
        print(s["w"], (w.mk.get(s["t"]) or {}).get("s"), "his price", s["p"], "$", s["u"], "warm", s["warm"], "offers at +0/0.3/1/5 s:", at(0), at(300), at(1000), at(5000))


def selftest():
    import tempfile
    a, tok = WALLETS["ZaiZoiBele"], int("016ef938f8f718653afd7e1136e3fe02790000000000000000000000000000001"[:64], 16)
    pad = lambda v: f"{v:064x}"
    ex = "0xe3333700ca9d93003f00f0f71f8515005f6c00aa"

    def line(i, side, give, want, taker=ex, wallet=a):
        return {"address": ex, "topics": [ORDER_FILLED, "0x" + pad(i), "0x" + pad(int(wallet, 16)), "0x" + pad(int(taker, 16))],
                "data": "0x" + "".join(map(pad, (side, tok, give, want, 0, 0, 0))), "transactionHash": f"0x{i}", "logIndex": "0x1",
                "blockTimestamp": hex(1000)}
    d = tempfile.mkdtemp()
    w = Watch(Log(d), WALLETS)
    t, r = str(tok), 1_000_000
    assert w.fill(line(1, 0, 60_000_000, 100_000_000), "n", r) is None                    # $60: not yet
    assert w.fill(line(1, 0, 60_000_000, 100_000_000), "n2", r + 5) is None and w.n["fills"] == 1    # second node: same fill
    w.book_msg(json.dumps([{"event_type": "book", "asset_id": t, "asks": [{"price": "0.61", "size": "50"}, {"price": "0.62", "size": "9"}],
                            "bids": [{"price": "0.59", "size": "5"}]}]), r + 50)
    s = w.fill(line(2, 0, 62_000_000, 100_000_000, taker="0x" + "1" * 40), "n", r + 1000)
    assert s and s["p"] == 0.61 and s["u"] == 122 and s["tk"] == 0 and s["warm"] == 1        # $122 within 5 s: a signal
    assert w.fill(line(3, 0, 500_000_000, 900_000_000), "n", r + 60_000) is None             # same side within 5 minutes: no
    assert w.fill(line(4, 1, 900_000_000, 500_000_000), "n", r + 400_000) is None            # a sale is never copied
    assert w.fill(line(5, 0, 500_000_000, 900_000_000, wallet="0x" + "2" * 40), "n", r) is None      # someone else
    assert w.fill(line(6, 0, 500_000_000, 900_000_000), "n", r + 500_000)["tk"] == 1
    w.until[t] = r + 90_000
    w.book_msg(json.dumps({"event_type": "price_change", "price_changes": [{"asset_id": t, "side": "SELL", "price": "0.61", "size": "0"}]}), r + 1500)
    inp = "0x12345678" + "ab" * 4 + pad(64) + pad(7) + pad(int(a, 16)) + pad(int(a, 16)) + pad(tok) + pad(6_000_000) + pad(10_000_000) + pad(0) + pad(0)
    assert parse_pending(inp, w.w) == [(a, "BUY", t)] and parse_pending(inp[:-128], {"0x" + "3" * 40: 1}) == []
    w.waiting("0x9", inp, r + 1600)
    w.log.flush()
    L = [json.loads(x) for x in open(w.log.path())]
    bk = [x for x in L if x["k"] == "bk"]
    assert bk[0]["a"] == [[0.61, 50.0], [0.62, 9.0]] and bk[-1]["a"] == [[0.62, 9.0]] and bk[0]["b"] == 0.59
    assert collections.Counter(x["k"] for x in L)["sig"] == 2 and any(x["k"] == "pre" for x in L)
    w.tidy()
    shutil.rmtree(d)
    print("copywatch selftest ok")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "run":
        asyncio.run(run())
    elif cmd == "watch":
        asyncio.run(watch(*sys.argv[2:]))
    elif cmd == "selftest":
        selftest()
    else:
        print(__doc__)
