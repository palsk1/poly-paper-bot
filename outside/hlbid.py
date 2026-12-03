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
    if not any(v.get("src") == "if" for v in spec.values()):
        for k, v in ironflow_list().items():
            spec.setdefault(k, v)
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
    # 4. coin prices, 1-minute: HL perp candles (last ~3.5 days) + Coinbase for older BTC/ETH/SOL
    px = load("px.json", {}) or {}
    for u in UNDER:
        d = px.setdefault(u, {})
        t1 = int(now * 1000)
        c = hl({"type": "candleSnapshot", "req": {"coin": u, "interval": "1m", "startTime": since, "endTime": t1}})
        for x in c if isinstance(c, list) else []:
            d[str(x["t"] // 1000)] = f(x["c"])
        say(f"  HL {u} 1m candles {len(c) if isinstance(c, list) else c}")
        if u == "HYPE":
            continue
        t = since // 1000
        while t < now:
            e = min(t + 300 * 60, int(now))
            r = get(f"https://api.exchange.coinbase.com/products/{u}-USD/candles",
                    {"granularity": 60, "start": time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t)), "end": time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(e))})
            for x in r if isinstance(r, list) else []:
                d.setdefault("cb" + str(int(x[0])), x[4])
            t = e
            time.sleep(0.25)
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


if __name__ == "__main__":
    os.makedirs(CACHE, exist_ok=True)
    cmd = sys.argv[1] if len(sys.argv) > 1 else "explore"
    globals()[cmd](*(sys.argv[2:] or [None]))
