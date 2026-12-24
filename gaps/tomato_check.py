#!/usr/bin/env python3
"""Attacks and size on rule S, all dates (after the sealed run). python3 gaps/tomato_check.py"""
import os, sys, time, collections
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
import tomato_model as M, tomato_final as Z, tomato_wait as W, tomato_test as X
A = X.films("all")
B = Z.bets(A, "S")
for b in B:
    if not b["win"]:
        m = next(m for m in b["f"]["ms"] if m["t"] == b["m"])
        print("LOST", b["m"], b["h"], "h before; final", M.val(m), "our quotes", [(c[1], c[2]) for c in m["c"][-26::4]])
for y in ("24", "25", "26"):
    X.show("year " + y, [b for b in B if time.strftime("%y", time.gmtime(b["end"])) == y])
X.show("Yes side", [b for b in B if b["yes"]]); X.show("No side", [b for b in B if not b["yes"]])
for lo, hi in ((.90, .92), (.93, .95), (.96, .98)):
    X.show(f"alone at {lo}-{hi}", Z.bets(A, "S", lo=lo, hi=hi))
for r, f, c in ((25, 100, 300), (50, 100, 300), (100, 100, 300), (250, 1000, 3000), (500, 2000, 6000), (1000, 4000, 12000), (3000, 12000, 40000)):
    b = Z.bets(A, "S", rung=r, film=f, cap=c); X.show(f"${r} a rung ${f} a film bank {c}", b); print(W.usd(b, A), "avg stake", round(sum(x["cost"] for x in b) / len(b)))
    s = [x for x in b if x["t"] > A[162]["end"] - 7 * 86400]; print("      sealed $ a day", round(sum(x["pay"] - x["cost"] for x in s) / 238, 2))
d = sorted(sum(v for v in [x["cost"]]) for x in Z.bets(A, "S", rung=1e9, film=1e9, cap=1e12))
print("dollars sold below our price, a rung: low fifth, middle, high fifth", round(d[len(d) // 5]), round(d[len(d) // 2]), round(d[-len(d) // 5]))
for back in (0, 24, 48):
    X.show(f"same bids {36 + back} to {back} h before", Z.bets(A, "S", h0=36 + back, h1=back))
wk = collections.Counter(int(f["end"] // (7 * 86400)) for f in A if f["end"] > A[162]["end"]); print("films a week lately", sum(wk.values()) / len(wk))
