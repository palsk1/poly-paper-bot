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


if __name__ == "__main__":
    os.makedirs(CACHE, exist_ok=True)
    cmd = sys.argv[1] if len(sys.argv) > 1 else "explore"
    globals()[cmd](*(sys.argv[2:] or [None]))
