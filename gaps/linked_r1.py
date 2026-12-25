#!/usr/bin/env python3
"""Gap 4, Rule 1 scored as written in backtest/gaps/linked_rule.md: Polymarket's hourly ladder priced by Kalshi's.
  python3 -m gaps.linked_poly build <from> <to> out.pkl   first, then
  python3 -m gaps.linked_r1 <results: pres|spot> <pkl> [more pkl]"""
import collections
import datetime as dt
import gzip
import json
import math
import pickle
import sys

RATE = 0.07                 # Polymarket's crypto fee until 20 Nov 2026; 0.01 from 21 Nov (our own bot noted the rate on every bet)
FEE_CUT = 1795219200        # 21 Nov 2026 00:00 UTC


def results():
    r = json.load(gzip.open("bt_cache/gap_linked/pres_ladder.json.gz"))
    return {s: float(m["p"][0]) > 0.5 for s, m in r.items() if m["closed"] and len(m["p"]) == 2 and max(map(float, m["p"])) > 0.99}


def bets(rows, need=0.05, looks=2, lag=1, late=0, given=RATE, usd=20, gap=95, coins=("BTC", "ETH"), res=None, minsize=5):
    """late = buy that many looks after the signal, at the offer standing then (its size too)."""
    by = collections.defaultdict(list)
    for r in rows:
        if r[3] == "hour" and r[0] in coins:
            by[r[10]].append(r)
    out, nores = [], 0
    for s, v in by.items():
        v.sort(key=lambda r: r[2])
        won = res.get(s) if res is not None else v[0][9]
        for side in ("yes", "no"):
            run, prev = 0, None
            rate = given if given is not None else 0.07 if v[0][1] < FEE_CUT else 0.01
            for i, r in enumerate(v):
                fr = r[12][lag] if side == "yes" else 1 - r[12][lag]
                q = r[8] if side == "yes" else [[1 - b[0], b[1]] for b in r[7]]
                ok = bool(q) and 0.02 <= q[0][0] <= 0.98 and q[0][1] >= minsize and fr - q[0][0] - rate * q[0][0] * (1 - q[0][0]) > need
                run = (run + 1 if prev is not None and r[2] - prev <= gap else 1) if ok else 0
                prev = r[2]
                if run >= looks:
                    if i + late >= len(v):
                        break
                    z = v[i + late]
                    q = z[8] if side == "yes" else [[1 - b[0], b[1]] for b in z[7]]
                    if late and (not q or q[0][0] > 0.98 or z[2] - r[2] > 200):
                        break
                    if won is None:
                        nores += 1
                        break
                    p, n = q[0][0], min(q[0][1], usd / q[0][0])
                    w = won if side == "yes" else not won
                    cost = n * (p + rate * p * (1 - p))
                    out.append(dict(slug=s, side=side, c=r[0], ev=r[1], t=z[2], left=(r[1] - z[2]) / 60, p=p, n=n, fair=fr, cost=cost, pnl=n * w - cost, won=w, k=r[4], rt=z[11]))
                    break
    return out, nores


def worse(b, x):
    return [dict(o, cost=o["cost"] + x * o["n"], pnl=o["pnl"] - x * o["n"]) for o in b]


def line(b, lab):
    if not b:
        return print(f"{lab:34s} none")
    g, gd = collections.defaultdict(float), collections.defaultdict(float)
    gc = collections.Counter()
    for o in b:
        g[o["ev"]] += o["pnl"]; gd[o["ev"] // 86400] += o["pnl"]; gc[o["ev"]] += o["cost"]
    c, p = sum(o["cost"] for o in b), sum(o["pnl"] for o in b)
    n = len(g)
    r = p / c
    se = math.sqrt(sum((g[e] - r * gc[e]) ** 2 for e in g) * n / max(1, n - 1)) / c
    top = sorted(g.values(), reverse=True)
    days = (max(gd) - min(gd) + 1)
    print(f"{lab:34s} {len(b):4d} bets {n:4d} hours won {sum(o['won'] for o in b):3d} in ${c:6.0f} P&L ${p:7.1f} per $100 {100 * r:+6.2f} (90% {100 * (r - 1.645 * se):+.1f} to {100 * (r + 1.645 * se):+.1f}) "
          f"$/day {p / days:+.2f} w/o best 5 hours ${p - sum(top[:5]):.1f} worst day ${min(gd.values()):.0f}")


if __name__ == "__main__":
    rows = []
    for f in sys.argv[2:]:
        rows += pickle.load(open(f, "rb"))
    rs = results() if sys.argv[1] == "pres" else None
    for rate in (0.07, 0.01, None):
        b, no = bets(rows, res=rs, given=rate)
        print("fee rate", rate, "no result for", no)
        line(b, "rule 1"); line(worse(b, 0.01), "  1c worse")
        for late in (1, 2):
            line(bets(rows, res=rs, given=rate, late=late)[0], f"  bought {late} look(s) later")
        h = sorted({o["ev"] for o in b})
        if h:
            m = h[len(h) // 2]
            line([o for o in b if o["ev"] < m], "  first half"); line([o for o in b if o["ev"] >= m], "  second half")
        for c in ("BTC", "ETH"):
            line([o for o in b if o["c"] == c], "  " + c)
