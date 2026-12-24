#!/usr/bin/env python3
"""Gap 3, the two written rules (backtest/gaps/closes_rule.md). python3 gaps/closes_final.py            picking dates
SEALED=1 python3 gaps/closes_final.py = sealed dates; SEALED=all = everything, halves, attacks and exam."""
import collections, itertools, math, os, random, sys, time
sys.path.insert(0, os.getcwd())
from gaps import closes_sim as S

SER = ["KXGOLDD", "KXSILVERD", "KXCOPPERD", "KXBRENTD", "KXNATGASD"]
day = lambda x: time.strftime("%F", time.gmtime(x["close"]))


def ok(r, z=2.0):
    return r["z"] is not None and r["z"] >= z and 800 <= r["bid"] <= 960 and r["ask"] <= 990 and 6 <= r["mn"] <= 60


def run(R, how="wait", usd=25, bank=300, cond=ok, worse=0, strict=False, share=1.0):
    """One bank for all series. Money in bets AND in standing bids counts: every minute the cheapest rungs get theirs first."""
    pos, spent = {}, collections.Counter()
    rows = sorted((r for r in R if cond(r)), key=lambda r: (r["close"] - 60 * r["mn"], r["bid"], r["tk"]))
    for t, g in itertools.groupby(rows, key=lambda r: r["close"] - 60 * r["mn"]):
        hold = 0.0
        for r in g:
            d, p = day(r), pos.get(r["tk"])
            if p and p["yes"] != r["yes"]:
                continue
            px = (r["px"] if how == "wait" else r["ask"]) / 1000
            room = min(usd - (p["raw"] if p else 0), bank - spent[d] - hold)
            want = int(room / px + 1e-9)
            if want < 1:
                continue
            got = (r["below"] + (r["at"] if r["front"] and not strict else 0)) if how == "wait" else r["taken"]
            n = min(int(got * share), want)
            if how == "wait":
                hold += (want - n) * px
            if n < 1:
                continue
            fee = 0 if how == "wait" else 0.07 * px * (1 - px)
            p = p or pos.setdefault(r["tk"], {"s": r["s"], "tk": r["tk"], "t": t, "close": r["close"], "yes": r["yes"], "raw": 0.0, "cost": 0.0,
                                              "sh": 0, "won": r["won"], "z": r["z"], "mn": r["mn"], "bid": r["bid"]})
            p["raw"] += n * px; p["sh"] += n; p["cost"] += n * (px + worse / 100 + fee)
            spent[d] += n * px
    out = list(pos.values())
    for p in out:
        p["pay"] = p["sh"] * float(p["won"]); p["ev"] = day(p)
    return out


def best5(b):
    g = collections.Counter()
    for x in b:
        g[day(x)] += x["pay"] - x["cost"]
    top = {d for d, _ in g.most_common(5)}
    return [x for x in b if day(x) not in top]


def main():
    D = {s: S.cached(s) for s in SER}
    A = sum(D.values(), [])
    nd = len({day(r) for r in A})
    print("days with markets", nd)
    for how in ("wait", "buy"):
        b = run(A, how)
        p = lambda n, x: print(f"{how:5s}{n:26s}{S.score(x)}")
        p("all five", b)
        print(f"     a day: ${sum(x['pay'] - x['cost'] for x in b) / nd:.2f}, most out in a day ${max(collections.Counter({d: sum(x['raw'] for x in b if day(x) == d) for d in {day(x) for x in b}}).values()):.0f}")
        for s in SER:
            p(s, [x for x in b if x["s"] == s])
        p("1c worse", run(A, how, worse=1))
        p("without best 5 days", best5(b))
        if how == "wait":
            p("never first in line", run(A, how, strict=True)); p("same, 1c worse", run(A, how, strict=True, worse=1))
        p("half the contracts", run(A, how, share=0.5))
        ds = sorted({day(r) for r in A}); h = ds[len(ds) // 2]
        p("first half", [x for x in b if day(x) < h]); p("second half", [x for x in b if day(x) >= h])
        p("control: no cushion", run(A, how, cond=lambda r: ok(r, -99) or (r["z"] is None and 800 <= r["bid"] <= 960 and r["ask"] <= 990 and 6 <= r["mn"] <= 60)))
        p("control: cushion under 2", run(A, how, cond=lambda r: r["z"] is not None and r["z"] < 2 and ok({**r, "z": 9})))
        if os.environ.get("SEALED"):
            p("by month", [])
            for m in sorted({day(x)[:7] for x in b}):
                p("  " + m, [x for x in b if day(x)[:7] == m])
        if os.environ.get("SEALED") == "all":
            import exam
            exam.score([{"ev": x["ev"], "t": x["t"], "cost": x["cost"], "pay": x["pay"]} for x in b], f"closes {how}", tries=150, log=False)


if __name__ == "__main__":
    main()
