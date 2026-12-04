"""Does the Kalshi bid trick (kc_maker: patient bid on the near-sure side late in a short crypto window,
held to the result) work on Hyperliquid's crypto yes/no bets (HIP-4 outcomes)? Research only, listen only, no keys.

    python3 outside/hlbid.py explore     # probe out_hlbid_explore: what windows exist, who trades, can a tape be rebuilt
    python3 outside/hlbid.py fetch [days]   # probe out_hlbid_fetch_30: rebuild trade tapes of settled outcomes from wallet fills
    python3 outside/hlbid.py report      # replay the bid rule, print the tables of backtest/hlbid.md

Data goes to bt_cache/out_hlbid/ (price store). Nothing here signs, logs in or places orders.
"""
import json, os, sys, time, gzip, math, collections

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from onchain import hl, f, short, kv, ts, say, get  # noqa: E402

CACHE = "bt_cache/out_hlbid"
UNDER = ("BTC", "ETH", "SOL", "HYPE")


def crypto_meta():
    meta = hl({"type": "outcomeMeta"})
    out = []
    for o in meta.get("outcomes", []) if isinstance(meta, dict) else []:
        d = kv(o.get("description"))
        u = d.get("underlying") or d.get("perp")
        if u not in UNDER:
            continue
        T = ts(d.get("expiry") or d.get("time") or "", "%Y%m%d-%H%M")
        out.append({"oid": o["outcome"], "name": o.get("name"), "u": u, "T": T, "d": d, "raw": o})
    return meta, out


def explore(arg=None):
    meta, outs = crypto_meta()
    say(f"meta keys {list(meta.keys())}; crypto outcomes {len(outs)}")
    say(f"sample raw {short(outs[:2], 700)}")
    now = time.time()
    by = collections.Counter((o["name"], o["d"].get("period") or o["d"].get("priceDescription", "")[:40], o["d"].get("seconds")) for o in outs)
    for k, n in by.most_common(30):
        say(f"  {n:>3} {k}")
    say("expiries (hours from now) of live crypto outcomes:")
    for o in sorted(outs, key=lambda x: x["T"] or 0)[:60]:
        say(f"  {o['oid']} {o['name'][:22]:22} {o['u']:4} T-{((o['T'] or 0) - now) / 3600:7.2f}h {short(o['d'], 160)}")
    mids = hl({"type": "allMids"})
    users = collections.Counter()
    for o in outs:
        for side in (0, 1):
            coin = f"#{10 * o['oid'] + side}"
            tr = hl({"type": "recentTrades", "coin": coin})
            if isinstance(tr, list):
                for t in tr:
                    for u in t.get("users") or []:
                        users[u] += 1
            if o is outs[0] and side == 0:
                say(f"recentTrades sample {coin}: {short(tr[:3] if isinstance(tr, list) else tr, 700)}")
        time.sleep(0.2)
    say(f"distinct wallets in recent crypto outcome trades: {len(users)}; top {users.most_common(15)}")
    # one near-sure book, both sides
    for o in outs[:6]:
        for side in (0, 1):
            coin = f"#{10 * o['oid'] + side}"
            bk = hl({"type": "l2Book", "coin": coin})
            lv = bk.get("levels") if isinstance(bk, dict) else None
            if lv:
                say(f"  book {coin} mid={mids.get(coin)}: bids {[(b['px'], b['sz'], b['n']) for b in lv[0][:4]]} asks {[(a['px'], a['sz'], a['n']) for a in lv[1][:4]]}")
    # candles on a live coin and a settled one
    t1 = int(now * 1000)
    if outs:
        c = hl({"type": "candleSnapshot", "req": {"coin": f"#{10 * outs[0]['oid']}", "interval": "1m", "startTime": t1 - 5 * 86400000, "endTime": t1}})
        say(f"live coin 1m candles: n={len(c) if isinstance(c, list) else c} first {short(c[:1] if isinstance(c, list) else c, 200)}")
    # fills of the busiest wallets
    since = int((now - 40 * 86400) * 1000)
    for w, n in users.most_common(8):
        fills, start = [], since
        for _ in range(12):
            r = hl({"type": "userFillsByTime", "user": w, "startTime": start, "aggregateByTime": False})
            if not isinstance(r, list) or not r:
                break
            fills += r
            if len(r) < 2000:
                break
            start = max(x["time"] for x in r) + 1
        oc = [x for x in fills if str(x.get("coin", "")).startswith("#")]
        if not oc:
            say(f"wallet {w[:10]} fills {len(fills)}, outcome 0")
            continue
        coins = {x["coin"] for x in oc}
        first = min(x["time"] for x in oc) / 1000
        say(f"wallet {w[:10]} seen {n}: fills {len(fills)} outcome {len(oc)} coins {len(coins)} since {time.strftime('%m-%d %H:%M', time.gmtime(first))} "
            f"maker share {sum(1 for x in oc if not x.get('crossed')) / len(oc):.2f} vol ${sum(f(x['px']) * f(x['sz']) for x in oc):,.0f}")
        say(f"   sample fill {short(oc[-1], 400)}")
    say("=== DONE ===")


def save(name, obj):
    with gzip.open(os.path.join(CACHE, name), "wt") as fh:
        json.dump(obj, fh)


def load(name, default=None):
    try:
        with gzip.open(os.path.join(CACHE, name), "rt") as fh:
            return json.load(fh)
    except Exception:
        return default


def kind_of(name, d):
    """Short label for an outcome's window type, from its description."""
    if name == "Recurring":
        return "daily_" + str(d.get("period"))
    pd = (d.get("priceDescription") or "").lower()
    tag = "touch" if "Touch" in str(name) else "scalar" if "scalar" in str(name) else "above"
    for k in ("weekly", "4h", "hourly", "1-hour candle", "15-minute candle", "5-minute candle", "1-minute candle", "perp mark", "perp trade"):
        if k in pd:
            return f"{tag}:{k.replace(' candle', '')}:s{d.get('seconds')}"
    return f"{tag}:{pd[:20]}:s{d.get('seconds')}"


def ironflow_list():
    lst = {}
    for q in UNDER:
        for off in range(0, 30000, 500):
            r = get("https://api.ironflow.sh/v1/markets", {"market_class": "prediction", "q": q, "include_inactive": "true", "limit": 500, "offset": off})
            d = r.get("data") if isinstance(r, dict) else None
            if not d:
                if off == 0:
                    say(f"  ironflow {q}: {short(r, 200)}")
                break
            for m in d:
                md = m.get("metadata") or {}
                if md.get("side_index") != 0:
                    continue
                desc = md.get("description") or ""
                k = kv(desc)
                if (k.get("perp") or k.get("underlying")) not in UNDER:
                    continue
                lst[str(md.get("outcome_id"))] = {"name": md.get("outcome_name"), "desc": desc}
            if len(d) < 500:
                break
            time.sleep(0.3)
    return lst


def fetch(days=None):
    """History: every crypto outcome fill of every wallet we can find (each trade shows up in both wallets' fills,
    joined by tid), the results of the settled outcomes, and 1-minute prices of the coins."""
    days = float(days or 16)
    now = time.time()
    since = int((now - days * 86400) * 1000)
    meta, outs = crypto_meta()
    # 1. wallets: recent trades of every listed outcome (crypto and not), plus known wallets
    wallets = collections.Counter()
    allo = meta.get("outcomes", [])
    for o in allo:
        for side in (0, 1):
            tr = hl({"type": "recentTrades", "coin": f"#{10 * o['outcome'] + side}"})
            for t in tr if isinstance(tr, list) else []:
                for u in t.get("users") or []:
                    wallets[u] += 1
        time.sleep(0.15)
    old = load("wallets.json", {}) or {}
    for w in old:
        wallets[w] += 0
    from onchain import WALLETS
    for w in WALLETS:
        wallets[w] += 0
    say(f"wallets found {len(wallets)}")
    # 2. fills, joined by tid
    tape = load("tape.json", {}) or {}
    seen_w = {}
    rounds = 0
    queue = [w for w, _ in wallets.most_common()]
    done = set()
    while queue and rounds < 400:
        w = queue.pop(0)
        if w in done:
            continue
        done.add(w)
        rounds += 1
        fills, start = [], since
        for _ in range(6):
            r = hl({"type": "userFillsByTime", "user": w, "startTime": start, "aggregateByTime": False})
            if not isinstance(r, list) or not r:
                break
            fills += r
            if len(r) < 2000:
                break
            start = max(x["time"] for x in r) + 1
        oc = [x for x in fills if str(x.get("coin", "")).startswith("#")]
        seen_w[w] = len(oc)
        for x in oc:
            k = str(x["tid"])
            t = tape.setdefault(k, {"c": x["coin"], "t": x["time"], "px": f(x["px"]), "sz": f(x["sz"]), "u": {}})
            t["u"][w[:12]] = [x["side"], bool(x.get("crossed")), f(x.get("fee"))]
        if rounds % 20 == 0:
            say(f"  {rounds} wallets read, tape {len(tape)} trades")
        time.sleep(0.3)
    save("tape.json", tape)
    save("wallets.json", seen_w)
    say(f"tape: {len(tape)} trades from {sum(1 for v in seen_w.values() if v)} wallets with outcome fills")
    # both sides of a trade seen?
    both = sum(1 for t in tape.values() if len(t["u"]) >= 2)
    say(f"  trades seen from both wallets: {both}")
    # 3. outcome specs and results
    spec = load("spec.json", {}) or {}
    for o in allo:
        spec[str(o["outcome"])] = {"name": o.get("name"), "desc": o.get("description")}
    oids = sorted({int(t["c"][1:]) // 10 for t in tape.values()})
    say(f"outcomes in tape {len(oids)}, specs known {sum(1 for o in oids if str(o) in spec)}")
    res = load("results.json", {}) or {}
    n = 0
    for oid in oids:
        if str(oid) in res:
            continue
        r = hl({"type": "settledOutcome", "outcome": oid})
        if n == 0:
            say(f"  settledOutcome sample {short(r, 500)}")
        n += 1
        if isinstance(r, dict) and r.get("settleFraction") is not None:
            res[str(oid)] = {"sf": f(r.get("settleFraction"), None), "raw": short(r, 600)}
            if str(oid) not in spec:
                sp = r.get("spec") or r.get("outcomeSpec") or {}
                if isinstance(sp, dict) and sp.get("description"):
                    spec[str(oid)] = {"name": sp.get("name"), "desc": sp.get("description")}
        time.sleep(0.25)
    save("results.json", res)
    save("spec.json", spec)
    say(f"results {len(res)}")
    # 4. coin prices, 1-minute: HL perp candles (last ~3.5 days) + Binance spot (USDT) for the older days
    px = load("px.json", {}) or {}
    for u in UNDER:
        d = px.setdefault(u, {})
        t1 = int(now * 1000)
        c = hl({"type": "candleSnapshot", "req": {"coin": u, "interval": "1m", "startTime": since, "endTime": t1}})
        for x in c if isinstance(c, list) else []:
            d[str(x["t"] // 1000)] = f(x["c"])
        say(f"  HL {u} 1m candles {len(c) if isinstance(c, list) else c}")
        t = since
        while t < t1:
            r = get("https://data-api.binance.vision/api/v3/klines", {"symbol": f"{u}USDT", "interval": "1m", "startTime": t, "limit": 1000})
            if not isinstance(r, list) or not r:
                break
            for x in r:
                d.setdefault("cb" + str(int(x[0]) // 1000), f(x[4]))
            t = int(r[-1][0]) + 60000
            time.sleep(0.1)
        say(f"  {u} points {len(d)}")
    save("px.json", px)
    say("=== DONE ===")


def rec(minutes=None):
    """Live recording for the exact rule: the book of every crypto outcome in its last 8 minutes every ~2 s,
    every trade on every crypto outcome (websocket), and the perp prices every ~2 s."""
    import threading
    import websocket  # websocket-client
    minutes = float(minutes or 240)
    path = os.path.join(CACHE, f"rec_{int(time.time())}.jsonl.gz")
    fh = gzip.open(path, "wt")
    lock = threading.Lock()

    def w(row):
        with lock:
            fh.write(json.dumps(row) + "\n")

    end = time.time() + 60 * minutes
    subs = set()
    state = {"ws": None}

    def connect():
        ws = websocket.create_connection("wss://api.hyperliquid.xyz/ws", timeout=30)
        state["ws"] = ws
        for c in subs:
            ws.send(json.dumps({"method": "subscribe", "subscription": {"type": "trades", "coin": c}}))

    def reader():
        last_ping = time.time()
        while time.time() < end:
            try:
                msg = state["ws"].recv()
            except Exception as e:
                say(f"  ws error {e!r}, reconnecting")
                time.sleep(2)
                try:
                    connect()
                except Exception:
                    pass
                continue
            if time.time() - last_ping > 30:
                try:
                    state["ws"].send(json.dumps({"method": "ping"}))
                except Exception:
                    pass
                last_ping = time.time()
            try:
                m = json.loads(msg)
            except Exception:
                continue
            if m.get("channel") == "trades":
                for t in m.get("data") or []:
                    w(["t", round(time.time(), 3), t.get("time"), t["coin"], t.get("side"), f(t.get("px")), f(t.get("sz")), t.get("tid")])

    connect()
    th = threading.Thread(target=reader, daemon=True)
    th.start()
    specs = {}
    last_meta = 0
    n = 0
    while time.time() < end:
        now = time.time()
        if now - last_meta > 60:
            _, outs = crypto_meta()
            for o in outs:
                if o["oid"] not in specs:
                    specs[o["oid"]] = o
                    w(["m", round(now, 3), o["oid"], o["name"], o["raw"].get("description"), o["T"]])
                for side in (0, 1):
                    c = f"#{10 * o['oid'] + side}"
                    if c not in subs:
                        subs.add(c)
                        try:
                            state["ws"].send(json.dumps({"method": "subscribe", "subscription": {"type": "trades", "coin": c}}))
                        except Exception:
                            pass
            last_meta = now
        mids = hl({"type": "allMids"})
        if isinstance(mids, dict):
            w(["p", round(time.time(), 3)] + [f(mids.get(u)) for u in UNDER])
        for oid, o in list(specs.items()):
            if not o["T"] or not (-30 < o["T"] - now < 8 * 60):
                continue
            bk = hl({"type": "l2Book", "coin": f"#{10 * oid}"})
            lv = bk.get("levels") if isinstance(bk, dict) else None
            if lv:
                w(["b", round(time.time(), 3), bk.get("time"), oid, [[f(x["px"]), f(x["sz"])] for x in lv[0][:5]], [[f(x["px"]), f(x["sz"])] for x in lv[1][:5]]])
        n += 1
        if n % 600 == 0:
            say(f"  {n} loops, {(end - time.time()) / 60:.0f} min left, outcomes known {len(specs)}")
        time.sleep(max(0.2, 2.0 - (time.time() - now)))
    with lock:
        fh.close()
    say(f"recorded to {path}")
    # results of what ended (own file, so a parallel fetch can't overwrite it)
    res = {}
    for oid, o in specs.items():
        if o["T"] and o["T"] < time.time() - 120 and str(oid) not in res:
            r = hl({"type": "settledOutcome", "outcome": oid})
            if isinstance(r, dict) and r.get("settleFraction") is not None:
                res[str(oid)] = {"sf": f(r.get("settleFraction"), None), "raw": short(r, 600)}
            time.sleep(0.25)
    save(os.path.basename(path).replace(".jsonl.gz", "_results.json.gz"), res)
    say(f"results {len(res)}")
    say("=== DONE ===")



# ================================================================ replay
BET = 10.0            # dollars a bid, like kc_maker
FEE_SETTLE = 0.0013   # per $1 paid out at settlement (taker-like rate seen on fills; makers 0.077c); buying is free


def short_kind(name, d):
    """Binary up/down-style windows we can replay; None for touch / bucket bets."""
    if name == "Recurring":
        return "daily" if d.get("class") == "priceBinary" else None
    if name != "template:binaryPrice":
        return None
    pd = (d.get("priceDescription") or "").lower()
    for k, lab in (("5-minute", "5min"), ("15-minute", "15min"), ("1-hour", "1h"), ("1-minute", "1m-candle"),
                   ("perp mark", "mark"), ("weekly", "weekly")):
        if k in pd:
            return lab
    return "trade"


def strike_of(d):
    return f(d.get("threshold") or d.get("targetPrice"), None)


def end_of(d):
    return ts(d.get("time") or d.get("expiry") or "", "%Y%m%d-%H%M")


def taker_dir0(tr):
    """(price of Yes, taker bought Yes?) for one tape trade, or None when it can't be told."""
    side = int(tr["c"][1:]) % 10
    tk = None
    for w, (sd, crossed, fee) in tr["u"].items():
        if crossed:
            tk = sd == "B"
            break
    if tk is None:
        mk = [sd for sd, crossed, fee in tr["u"].values() if not crossed]
        if not mk:
            return None
        tk = mk[0] != "B"
    if side == 0:
        return tr["px"], tk
    return 1 - tr["px"], not tk


class Spot:
    def __init__(self, px):
        self.s = {}
        for u, d in (px or {}).items():
            hl_ = {int(k): v for k, v in d.items() if not k.startswith("cb")}
            cb = {int(k[2:]): v for k, v in d.items() if k.startswith("cb")}
            m = dict(cb)
            m.update(hl_)          # Hyperliquid's own perp where we have it
            self.s[u] = m

    def at(self, u, t):
        """last 1-minute close at or before t, and the RMS 1-minute log move of the hour before."""
        m = self.s.get(u)
        if not m:
            return None, None
        t0 = int(t // 60 * 60) - 60
        p = m.get(t0)
        if p is None:
            return None, None
        rs = []
        for k in range(60):
            a, b = m.get(t0 - 60 * (k + 1)), m.get(t0 - 60 * k)
            if a and b:
                rs.append(math.log(b / a))
        if len(rs) < 30:
            return p, None
        return p, math.sqrt(sum(r * r for r in rs) / len(rs))


def zval(p, sd, K, mins):
    if not p or not sd or not K or mins <= 0:
        return None
    return (p - K) / (sd * p * math.sqrt(mins))


def bet_row(ev, t, lead, price, sh, won, kind, extra=None):
    cost = price * sh
    pay = (1.0 - FEE_SETTLE) * sh if won else 0.0
    r = {"ev": ev, "t": t, "cost": cost, "pay": pay, "sh": sh, "q": price, "won": won, "kind": kind, "lead": lead}
    if extra:
        r.update(extra)
    return r


def replay_tape(z_min=2.0, lo=0.95, start_min=5.5, stop_min=0.75, fixed=None, kinds=None):
    """kc_maker on the rebuilt history. Signal: first minute from `start_min` to `stop_min` before the end where the
    coin's distance from the strike is z_min+ and the leading side last traded at `lo`+. Bid one tick over the price
    the next seller hits (fixed=None) or at a fixed price. Filled by later seller-taker trades of the leading side
    (in Yes terms: taker sells Yes at <= bid, or taker buys Yes at >= 1-bid for a No bid), up to $BET."""
    spec, res, tape = load("spec.json", {}), load("results.json", {}), load("tape.json", {})
    spot = Spot(load("px.json", {}))
    by = collections.defaultdict(list)
    for tr in tape.values():
        d = taker_dir0(tr)
        if d:
            by[int(tr["c"][1:]) // 10].append((tr["t"] / 1000, d[0], d[1], tr["sz"]))
    bets, why = [], collections.Counter()
    for oid, trs in by.items():
        sp = spec.get(str(oid))
        if not sp:
            why["no spec"] += 1
            continue
        d = kv(sp.get("desc"))
        kind = short_kind(sp.get("name"), d)
        if not kind or (kinds and kind not in kinds):
            why["other kind"] += 1
            continue
        r = res.get(str(oid))
        if not r or r.get("sf") not in (0.0, 1.0):
            why["no result"] += 1
            continue
        T, K, u = end_of(d), strike_of(d), d.get("perp") or d.get("underlying")
        if not T or not K:
            why["no time/strike"] += 1
            continue
        trs.sort()
        sig = None
        m = start_min
        while m >= stop_min:
            t = T - m * 60
            p, sd = spot.at(u, t)
            z = zval(p, sd, K, m)
            if z is not None and abs(z) >= z_min:
                lead = 0 if z > 0 else 1
                last = [x for x in trs if x[0] <= t]
                if last:
                    q = last[-1][1] if lead == 0 else 1 - last[-1][1]
                    if lo <= q < 1:
                        sig = (t, lead, z)
                        break
            m -= 0.25
        if not sig:
            why["no signal"] += 1
            continue
        t, lead, z = sig
        want, got, paid = None, 0.0, 0.0
        for (tt, py, tkbuy, sz) in trs:
            if tt <= t or tt >= T:
                continue
            ql = py if lead == 0 else 1 - py
            seller_of_lead = (not tkbuy) if lead == 0 else tkbuy
            if not seller_of_lead or ql < lo:
                continue
            bid = fixed if fixed else min(0.99999, ql + 0.00001)
            if fixed and ql > fixed:
                continue
            if want is None:
                want = BET / bid
            take = min(sz, want - got)
            got += take
            paid += take * bid
            if got >= want - 1e-9:
                break
        if got <= 0:
            why["signal, never filled"] += 1
            continue
        won = (r["sf"] == 1.0) == (lead == 0)
        bets.append(bet_row(oid, t, lead, paid / got, got, won, kind, {"z": round(z, 2), "u": u}))
        why["bet"] += 1
    return bets, why


def per100(bets):
    c = sum(b["cost"] for b in bets)
    return 100 * (sum(b["pay"] for b in bets) - c) / c if c else 0.0


def line(bets, label):
    lost = sum(1 for b in bets if not b["won"])
    pnl = sum(b["pay"] - b["cost"] for b in bets)
    return (f"| {label} | {len(bets)} | {lost} | {sum(b['cost'] for b in bets):,.0f} | {pnl:+,.2f} | {per100(bets):+.2f} | "
            f"{sum(b['q'] for b in bets) / len(bets) * 100 if bets else 0:.2f}c |")


def replay_rec(z_min=2.0, lo=0.95, start_min=5.5, stop_min=0.75):
    """The exact rule on the live recording(s): real best bid every ~2 s, bid one tick over it, filled only by later
    seller-taker trades at or under our bid (we are first in line), held to the result."""
    import glob
    out, why = [], collections.Counter()
    for path in sorted(glob.glob(os.path.join(CACHE, "rec_*.jsonl.gz"))):
        res = load(os.path.basename(path).replace(".jsonl.gz", "_results.json.gz"), {}) or {}
        res.update(load("results.json", {}) or {})
        meta, books, trades, mids = {}, collections.defaultdict(list), collections.defaultdict(list), []
        with gzip.open(path, "rt") as fh:
            for ln in fh:
                try:
                    r = json.loads(ln)
                except Exception:
                    continue
                if r[0] == "m":
                    meta[r[2]] = (r[3], kv(r[4]), r[5])
                elif r[0] == "b":
                    books[r[3]].append((r[1], r[4], r[5]))
                elif r[0] == "t":
                    trades[int(r[3][1:]) // 10].append((r[2] / 1000 if r[2] else r[1], int(r[3][1:]) % 10, r[4], r[5], r[6]))
                elif r[0] == "p":
                    mids.append(r[1:])
        # 1-minute closes from the 2-second mids, plus the stored 1-minute candles before the recording
        spot = Spot(load("px.json", {}))
        for row in mids:
            for i, u in enumerate(UNDER):
                if row[1 + i]:
                    spot.s.setdefault(u, {})[int(row[0] // 60 * 60)] = row[1 + i]
        why["windows recorded"] += len(books)
        for oid, bk in books.items():
            if oid not in meta:
                continue
            name, d, T = meta[oid]
            kind = short_kind(name, d)
            r = res.get(str(oid))
            if not kind or not T:
                why["other kind"] += 1
                continue
            if not r or r.get("sf") not in (0.0, 1.0):
                why["no result"] += 1
                continue
            K, u = strike_of(d), d.get("perp") or d.get("underlying")
            sig = None
            for (t, bids, asks) in sorted(bk):
                mins = (T - t) / 60
                if not (stop_min <= mins <= start_min) or not bids or not asks:
                    continue
                yb, ya = bids[0][0], asks[0][0]
                lead = 0 if yb + ya > 1 else 1
                lb = yb if lead == 0 else 1 - ya
                if not (lo <= lb < 0.99):
                    continue
                p, sd = spot.at(u, t + 60)          # newest minute close (the mid of this very minute)
                z = zval(p, sd, K, mins)
                if z is None or abs(z) < z_min or (z > 0) != (lead == 0):
                    continue
                sig = (t, lead, min(0.99999, round(lb + 0.00001, 5)), z)
                break
            if not sig:
                why["no signal"] += 1
                continue
            t, lead, bid, z = sig
            want, got = BET / bid, 0.0
            for (tt, side, tside, px, sz) in sorted(trades.get(oid, [])):
                if tt <= t or tt >= T:
                    continue
                # Yes terms; HL trade side = the taker's side on that coin (B = bought)
                py = px if side == 0 else 1 - px
                tk_buy_yes = (tside == "B") if side == 0 else (tside != "B")
                if lead == 0 and not tk_buy_yes and py <= bid:
                    got += min(sz, want - got)
                if lead == 1 and tk_buy_yes and py >= 1 - bid:
                    got += min(sz, want - got)
                if got >= want - 1e-9:
                    break
            if got <= 0:
                why["signal, never filled"] += 1
                continue
            won = (r["sf"] == 1.0) == (lead == 0)
            out.append(bet_row(oid, t, lead, bid, got, won, kind, {"z": round(z, 2), "u": u}))
            why["bet"] += 1
    return out, why


def late_trades():
    """Every tape trade in the last 5.5 to 0.75 minutes of a replayable window where the taker got the near-sure
    side at 95c+: who started it (buyer or seller) and what that side paid."""
    spec, res, tape = load("spec.json", {}), load("results.json", {}), load("tape.json", {})
    rows = []
    for tr in tape.values():
        oid = int(tr["c"][1:]) // 10
        sp = spec.get(str(oid))
        if not sp:
            continue
        d = kv(sp.get("desc"))
        k = short_kind(sp.get("name"), d)
        r = (res.get(str(oid)) or {}).get("sf")
        if not k or r not in (0.0, 1.0):
            continue
        T, t = end_of(d), tr["t"] / 1000
        x = taker_dir0(tr)
        if not T or not x or not (T - 330 <= t < T - 45):
            continue
        py, tkbuy = x
        for side, q in ((0, py), (1, 1 - py)):
            if 0.95 <= q < 1:
                buyer_started = tkbuy == (side == 0)
                rows.append({"oid": oid, "kind": k, "t": t, "side": side, "q": q, "sz": tr["sz"],
                             "won": (r == 1.0) == (side == 0), "buyer_started": buyer_started})
    return rows


def report(arg=None):
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import exam
    say("## History (rebuilt from wallet fills)")
    spec, res, tape = load("spec.json", {}), load("results.json", {}), load("tape.json", {})
    say(f"tape trades {len(tape)}, outcomes with results {len(res)}, specs {len(spec)}")
    kinds = collections.Counter()
    for tr in tape.values():
        sp = spec.get(str(int(tr["c"][1:]) // 10))
        kinds[short_kind(sp.get("name"), kv(sp.get("desc"))) if sp else "?"] += 1
    say(f"trades by kind {kinds.most_common()}")
    if tape:
        tt = [v["t"] for v in tape.values()]
        say(f"from {time.strftime('%m-%d %H:%M', time.gmtime(min(tt) / 1000))} to {time.strftime('%m-%d %H:%M', time.gmtime(max(tt) / 1000))}")
    tries = 0
    rows = []
    allbets = {}
    for (zm, lo, st, fx, lab) in ((2.0, 0.95, 5.5, None, "rule z2 95c+ last 5.5 min, tick over the hit price"),
                                  (2.3, 0.95, 5.5, None, "real bot z2.3"),
                                  (2.0, 0.90, 10, None, "z2 90c+ from 10 min"),
                                  (2.0, 0.95, 5.5, 0.97, "fixed 97c bid"),
                                  (2.0, 0.95, 5.5, 0.98, "fixed 98c bid"),
                                  (2.0, 0.95, 5.5, 0.99, "fixed 99c bid"),
                                  (0.0, 0.95, 5.5, None, "no cushion check, 95c+")):
        b, why = replay_tape(zm, lo, st, 0.75, fx)
        tries += 1
        allbets[lab] = b
        rows.append(line(b, lab))
        say(f"  {lab}: {dict(why)}")
    say("| Version | Bets | Lost | Bought $ | P&L $ | Per $100 | Avg price |")
    say("|---|---|---|---|---|---|---|")
    for r in rows:
        say(r)
    main = allbets["rule z2 95c+ last 5.5 min, tick over the hit price"]
    say("by window kind (main rule):")
    for k in sorted({b["kind"] for b in main}):
        say(line([b for b in main if b["kind"] == k], k))
    for k in sorted({b["u"] for b in main}):
        say(line([b for b in main if b["u"] == k], k))
    say("losses one by one (main rule):")
    for b in main:
        if not b["won"]:
            say(f"  {b['ev']} {b['kind']} {b['u']} {time.strftime('%m-%d %H:%M', time.gmtime(b['t']))} paid {b['q'] * 100:.2f}c z {b['z']} ${b['cost']:.2f}")
    days = collections.defaultdict(float)
    for b in main:
        days[time.strftime('%m-%d', time.gmtime(b['t']))] += b["pay"] - b["cost"]
    say(f"by day $: {dict(sorted(days.items()))}")
    say("## Live recording (real books)")
    rb, why = replay_rec()
    say(f"  {dict(why)}")
    say(line(rb, "recording, rule z2"))
    rb23, _ = replay_rec(2.3)
    say(line(rb23, "recording, z2.3"))
    for b in rb:
        say(f"  {b['ev']} {b['kind']} {b['u']} {'won' if b['won'] else 'LOST'} at {b['q'] * 100:.3f}c {b['sh']:.0f} sh z {b['z']}")
    say("## Who trades the near-sure side late (history)")
    lt = late_trades()
    say(f"trades at 95c+ in the last 5.5 min: {len(lt)}; started by a seller (what fills a waiting bid): "
        f"{sum(1 for x in lt if not x['buyer_started'])}; by a buyer taking an offer: {sum(1 for x in lt if x['buyer_started'])}")
    pq = collections.Counter(("<98c" if x["q"] < 0.98 else "98-99.5c" if x["q"] < 0.995 else "99.5c+") for x in lt)
    say(f"prices: {dict(pq)}; that side lost {sum(1 for x in lt if not x['won'])} times")
    cb = [bet_row(x["oid"], x["t"], x["side"], x["q"], x["sz"], x["won"], x["kind"]) for x in lt if x["buyer_started"]]
    say(line(cb, "copy the late buyers at their price"))
    say("## Exam")
    exam.score(main, "Hyperliquid short crypto windows, kc_maker bid", tries=tries + 1, src="outside/hlbid.py report",
               note="0 fills: late near-sure trades are all buyers at 99.9c+", status="dropped")
    exam.score(cb, "Hyperliquid late buyers at 95c+ (copying the takers)", tries=tries + 2, src="outside/hlbid.py report",
               status="dropped")
    say("=== DONE ===")


if __name__ == "__main__":
    os.makedirs(CACHE, exist_ok=True)
    cmd = sys.argv[1] if len(sys.argv) > 1 else "explore"
    globals()[cmd](*(sys.argv[2:] or [None]))
