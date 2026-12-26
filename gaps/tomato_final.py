#!/usr/bin/env python3
"""The two written rules, scored. python3 gaps/tomato_final.py pick|sealed  (sealed opens the newest third)"""
import os, sys, time
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
import tomato_wait as W, tomato_test as X, tomato as T

SER = T.rj("markets")["series"]
tv = lambda f: "RTTV" in SER[f["ms"][0]["s"]]["terms"]
RULES = {"W": dict(h0=24), "S": dict(h0=36)}


def bets(F, r, **k):
    a = {**dict(h1=0, lo=.90, hi=.98, rung=100, film=200, never=True), **RULES[r], **k}
    return W.bank([f for f in F if r == "W" or not tv(f)], **a)[0]


def rows(name, F, r):
    B = bets(F, r)
    X.show(f"{name} rule {r}", B); print(W.usd(B, F))
    X.show("   1c more", bets(F, r, extra=.01))
    return B


def main(what="pick"):
    A = X.films("all")
    n = len(A) * 2 // 3
    P, S = A[:n], A[n:]
    for r in RULES:
        rows("PICK", P, r)
    if what != "sealed":
        return
    import exam
    print("sealed from", time.strftime("%Y-%m-%d", time.gmtime(S[0]["end"])), "to", time.strftime("%Y-%m-%d", time.gmtime(S[-1]["end"])))
    for r in RULES:
        rows("SEALED", S, r)
        B = rows("ALL", A, r)
        print("lost:", [(b["m"], b["h"], round(b["px"], 2), "Yes" if b["yes"] else "No", round(b["cost"]), time.strftime("%y-%m-%d", time.gmtime(b["end"]))) for b in B if not b["win"]])
        for nm, k in (("first in line when in front", dict(never=False)), ("half the contracts", dict(share=.5)), ("10 min late", dict(late=600)), ("30 min late", dict(late=1800)),
                      ("quote 1 h old at most", dict(back=1)), ("$25 a rung", dict(rung=25)), ("$250 a rung, bank 3000", dict(rung=250, film=1000, cap=3000)), ("bids 80-89c", dict(lo=.8, hi=.89)), ("bids 50-79c", dict(lo=.5, hi=.79))):
            X.show("   ALL " + nm, bets(A, r, **k)); X.show("     sealed " + nm, bets(S, r, **k))
        exam.score([{"ev": b["ev"], "t": b["t"], "cost": b["cost"], "pay": b["pay"]} for b in B], f"tomato {r}", tries=TRIES, log=False)


TRIES = 200
if __name__ == "__main__":
    main(*sys.argv[1:])
