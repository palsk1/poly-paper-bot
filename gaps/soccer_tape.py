#!/usr/bin/env python3
"""Soccer idea 6c on real trade lists. look = choosing (older two thirds); final = the written rules, once on the sealed games."""
import random
from soccer_late import *


def feat(R):
    """Adds gap (model chance minus best bid) and drop (how far this side's bid is under its highest of the last 10 minutes)."""
    H = collections.defaultdict(dict)
    for r in R:
        H[(r["tk"], r["yes"])][r["t"]] = r["b"]
    for r in R:
        h = H[(r["tk"], r["yes"])]
        r["g"] = r["p"] - r["b"]
        r["drop"] = max([x for x in (h.get(r["t"] - 60 * k) for k in range(0, 11)) if x is not None]) - r["b"]
    return R


def ok(g0=4, lo=85, hi=98, u0=20, u1=70, d=4, g1=99, extra=None):
    return lambda r: lo <= r["b"] < hi and g0 <= r["g"] < g1 and u0 <= r["u"] < u1 and r["drop"] < d and (extra is None or extra(r))


def show(n, B):
    return summ(n, B) + f" ${sum(b['pay'] - b['cost'] for b in B):+.0f}"


def look():
    R, T = feat(rows()), tapes()
    R = [r for r in R if r["tk"] in T]
    print("games", len({r["ev"] for r in R}), "tapes", len(T), flush=True)
    W = lambda n, f, **k: print(show(n, tbets(R, T, f, **k)), flush=True)
    W("control 85-98, any gap", ok(-99))
    for a, b in ((-99, -3), (-3, 0), (0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 8), (8, 99)):
        W(f"gap {a}-{b}", ok(a, g1=b))
    for g in (2, 3, 4, 5, 6):
        W(f"gap {g}+", ok(g)); W(f"gap {g}+ min 65-90", ok(g, u1=45)); W(f"gap {g}+ stoppage", ok(g, u0=45))
    for lo, hi in ((70, 80), (80, 85), (85, 90), (90, 95), (95, 98)):
        W(f"gap 4+ {lo}-{hi}", ok(4, lo, hi)); W(f"gap 3+ {lo}-{hi}", ok(3, lo, hi))
    W("gap 4+, no drop filter", ok(4, d=999)); W("gap 4+, dropped 4+", ok(4, d=999, extra=lambda r: r["drop"] >= 4))
    for x in ("lead", "draw", "trail", "level"):
        W(f"gap 4+ {x}", ok(4, extra=lambda r: r["role"] == x))
    W("gap 4+ strict", ok(4), strict=True); W("gap 4+ 1c worse", ok(4), worse=1); W("gap 4+ strict 1c worse", ok(4), worse=1, strict=True)


RULE = {"T": ok(2.5, 80, 98, u1=45, extra=lambda r: r["role"] == "trail" and not r["yes"]), "M": ok(4, 85, 98, u1=45, extra=lambda r: r["role"] != "draw")}


def bank(B, R, usd=50, cash=300.0):
    """The same bets in time order on one $300 account; a game is skipped when less than usd is free. Money back 45 min later."""
    out, free, got, skip, low = [], cash, 0.0, 0, cash
    for b in sorted(B, key=lambda b: b["t"]):
        for x in [x for x in out if x[0] <= b["t"]]:
            free += x[1]
            out.remove(x)
        if free < b["cost"]:
            skip += 1
            continue
        free -= b["cost"]
        low = min(low, free)
        got += b["pay"] - b["cost"]
        out.append((b["t"] + 60 * (60 - b["r"]["u"] + 12), b["pay"]))
    return f"$300 bank: made ${got:+.0f}, skipped {skip}, least free ${low:.0f}"


def final():
    import exam, time
    T = tapes()
    O, N = feat(rows()), feat(rows(sealed=True))
    for k, f in RULE.items():
        print("=====", k)
        for n, kw in (("", {}), (" strict", {"strict": True}), (" 1c worse", {"worse": 1}), (" strict 1c worse", {"strict": True, "worse": 1})):
            a, b = tbets(O, T, f, usd=50, **kw), tbets(N, T, f, usd=50, **kw)
            print(show(f"{k} older{n}", a)[:200]); print(show(f"{k} SEALED{n}", b)[:200]); print(show(f"{k} all{n}", a + b)[:200], flush=True)
        a, b = tbets(O, T, f, usd=50), tbets(N, T, f, usd=50)
        al = a + b
        top = {x["ev"] for x in sorted(al, key=lambda x: x["cost"] - x["pay"])[:5]}
        print(show(f"{k} all without best 5", [x for x in al if x["ev"] not in top])[:200])
        d = collections.defaultdict(float)
        for x in al:
            d[time.strftime("%Y-%m-%d", time.gmtime(x["t"]))] += x["pay"] - x["cost"]
        days = (max(x["t"] for x in al) - min(x["t"] for x in al)) / 86400
        print(f"days {days:.0f}, a day ${sum(d.values()) / days:.2f}, sealed a day ${sum(x['pay'] - x['cost'] for x in b) / ((max(x['t'] for x in b) - min(x['t'] for x in b)) / 86400):.2f}, worst days", sorted(round(v) for v in d.values())[:4], bank(al, None))
        m = collections.defaultdict(float)
        for x in al:
            m[time.strftime("%Y%m", time.gmtime(x["t"]))] += x["pay"] - x["cost"]
        print({q: round(v) for q, v in sorted(m.items())})
        exam.score([{q: x[q] for q in ("ev", "t", "cost", "pay")} for x in al], f"soccer {k}", tries=420, log=False)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
