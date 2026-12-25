#!/usr/bin/env python3
"""Gap 8: attacks on rule G (all dates).  python3 gaps/counts_attack.py"""
import collections
import statistics as st
import sys

sys.path[:0] = [".", "gaps"]
import counts_final as F
import counts_lib as L
import exam

if __name__ == "__main__":
    r = F.raw("all", usd=2000)
    b = F.sized(r)
    print(L.line("rule", b))
    print(L.line("only 1/4 of the contracts reach us, strict line", F.sized([dict(x, cost=x["cost"] / 4, pay=x["pay"] / 4, sh=x["sh"] / 4) for x in F.raw("all", usd=100, strict=True)])))
    print(L.line("last look only (11 pm)", F.sized([x for x in r if x["left"] <= 1])))
    print(L.line("since daily diesel (Aug 2)", F.sized([x for x in r if x["day"] >= "2026-08-02"])), F.dollars(F.sized([x for x in r if x["day"] >= "2026-08-02"])))
    print("since daily gas (26 Mar):", F.dollars([x for x in b if x["ev"] >= "2026-03-26"]))
    for a, c in ((.5, .85), (.98, .99)):
        print(L.line(f"control: same bid at {a}-{c}", F.sized(F.raw("all", lo=a, hi=c))))
    t = collections.Counter()
    for x in r:
        t[x["m"] + x["side"]] += x["cost"]
    print("dollars really sold to such a bid per rung (at most $2,000 an hour): middle", round(st.median(t.values())), "quarter under", round(st.quantiles(t.values(), n=4)[0]))
    for g, lad, night in ((50, 300, 300), (100, 600, 1000), (250, 1500, 3000), (1000, 6000, 1e9)):
        B = F.sized(r, g, lad, night)
        print(L.line(f"${g} a rung, ${lad} a ladder, ${night:.0f} a night", B), "| since 26 Mar", F.dollars([x for x in B if x["ev"] >= "2026-03-26"]))
    wd = collections.defaultdict(list)
    import datetime as dt
    for x in b:
        wd[dt.date.fromisoformat(x["ev"]).strftime("%a")].append(x)
    print({k: round(100 * sum(x["pay"] - x["cost"] for x in v) / sum(x["cost"] for x in v), 1) for k, v in wd.items()})
    for sd in ("yes", "no"):
        print(L.line("side " + sd, [x for x in b if x["side"] == sd]))
    print(exam.score([{**x, "pnl": x["pay"] - x["cost"]} for x in b], "gap8 rule G", tries=150, log=False))
