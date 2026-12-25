"""Turn the hourly looks of temp_look into one bet list for a rule: wait an hour at a time, at most `usd` per market side. Research only."""
import random
from collections import defaultdict


def bets(R, rule, usd=10, worse=0.0):
    by = defaultdict(list)
    for r in R:
        by[r["tk"], r["side"]].append(r)
    out = []
    for (tk, side), x in by.items():
        x.sort(key=lambda r: r["t"])
        left, n, cost, t0 = usd, 0, 0, None
        for r in x:
            if left < 1:
                break
            if not rule(r) or r["fn"] < 1:
                continue
            k = min(int(left / r["px"]), int(r["fn"]))
            if k < 1:
                continue
            n += k; cost += k * (r["px"] + worse); left -= k * r["px"]; t0 = t0 or r["ft"]
        if n:
            out.append({"ev": r["st"] + r["d"], "t": t0, "d": r["d"], "kind": r["kind"], "tk": tk, "side": side, "n": n, "stake": cost, "pnl": n * x[0]["win"] - cost, "win": x[0]["win"]})
    return out


def per100(b):
    c = sum(x["stake"] for x in b)
    return 100 * sum(x["pnl"] for x in b) / c if c else 0


def luck(b, key="ev", n=600, seed=1):
    g = defaultdict(lambda: [0, 0])
    for x in b:
        g[x[key]][0] += x["pnl"]; g[x[key]][1] += x["stake"]
    g, rnd, o = list(g.values()), random.Random(seed), []
    for _ in range(n):
        s = rnd.choices(g, k=len(g))
        o.append(100 * sum(a for a, _ in s) / max(1e-9, sum(c for _, c in s)))
    o.sort()
    return o[int(.05 * n)], o[int(.95 * n)]


def line(R, name, rule, usd=10):
    b = bets(R, rule, usd)
    if not b:
        return print(name, "none")
    days = sorted({r["d"] for r in R}); mid = days[len(days) // 2]
    ev = defaultdict(float)
    for x in b:
        ev[x["ev"]] += x["pnl"]
    top = set(sorted(ev, key=ev.get)[-5:])
    lo, hi = luck(b)
    dlo, _ = luck(b, "d")
    print(f"{name:34s} bets {len(b):5d} lost {sum(1 - x['win'] for x in b):4d} days {len(ev):4d} | {per100(b):6.2f} ({lo:.2f}..{hi:.2f}; by date {dlo:.2f}) | halves "
          f"{per100([x for x in b if x['d'] < mid]):.2f} {per100([x for x in b if x['d'] >= mid]):.2f} | 1c worse {per100(bets(R, rule, usd, .01)):.2f} | no top5 {per100([x for x in b if x['ev'] not in top]):.2f} | ${sum(ev.values()) / len(days):.2f}/day stake ${sum(x['stake'] for x in b) / len(days):.0f}")
