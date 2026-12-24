"""Sealed score of backtest/gaps/temp_rain_rule.md, exactly as written. Research only."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exam, temp, temp_rain, temp_score as SC, temp_sim as T
g = lambda r: round((r["ask"] - r["bid"]) * 100)
MAIN = lambda r: r["side"] == 0 and g(r) >= 2
NOW = lambda r: r["side"] == 0
TZ = {}


def buy(R):
    return [dict(r, px=r["ask"] + .07 * r["ask"] * (1 - r["ask"]) + .005, ft=r["t"], fn=r["nb"]) for r in R if r["ask"] <= .985]


P, S = temp_rain.rows("pick"), temp_rain.rows("sealed")
for n, R in (("picking", P), ("SEALED", S), ("all", P + S)):
    T.line(R, n + " wait No", MAIN); T.line(buy(R), n + " buy No now", NOW)
for m in sorted({r["d"][:7] for r in S}):
    T.line([r for r in S if r["d"][:7] == m], m + " wait", MAIN)
for u in (5, 25, 50, 100):
    T.line(P + S, f"all wait ${u}", MAIN, u)
b = T.bets(P + S, MAIN)
exam.score([{"ev": x["ev"], "t": x["t"], "cost": x["stake"], "pay": x["stake"] + x["pnl"]} for x in b], "KXRAIN wait on No", tries=28, src="gaps/temp_rain.py", log=False)


def bank(R, rule, usd, cap=300, back=10):
    from collections import defaultdict
    free, busy, res, left, skip, peak = cap, [], defaultdict(float), {}, 0, 0
    for r in sorted((r for r in R if rule(r)), key=lambda r: (r["t"], r["tk"])):
        for b in [b for b in busy if b[0] <= r["t"]]:
            free += b[1]; busy.remove(b)
        want = left.get(r["tk"], usd)
        q = int(want / r["px"])
        if q < 1:
            continue
        if free < q * r["px"]:
            skip += 1
            continue
        got = min(q, int(r["fn"]))
        free -= q * r["px"]
        peak = max(peak, cap - free)
        if got < q:
            busy.append((r["t"] + 3600, (q - got) * r["px"]))
        if got:
            busy.append((r["t"] + (24 - r["h"] + back) * 3600, got * r["win"]))
            left[r["tk"]] = want - got * r["px"]
            res[r["d"]] += got * (r["win"] - r["px"])
    days, v = len({r["d"] for r in R}), sorted(res.values())
    print(f"  bank ${cap}, ${usd} a market: ${sum(v) / days:.2f} a day, skipped {skip / days:.1f} bids a day, most out ${peak:.0f}, worst day ${v[0]:.2f}, 1 in 20 days worse than ${v[len(v) // 20]:.2f}, days behind {sum(x < 0 for x in v)} of {days}")


for n, R in (("SEALED", S), ("all", P + S)):
    print(n)
    for u in (5, 10, 15, 25):
        bank(R, MAIN, u)
print("cities a day", sorted({(d[:7], len({r["st"] for r in P + S if r["d"] == d})) for d in {r["d"] for r in P + S}})[::25])
one = {}
for r in P + S:
    if MAIN(r) and r["fn"] >= 1:
        one.setdefault(r["tk"], r)
for x in sorted(b, key=lambda x: x["pnl"])[:6] + sorted(b, key=lambda x: x["pnl"])[-6:]:
    r = one[x["tk"]]
    print(x["tk"], round(x["pnl"], 2), x["n"], "hour", r["h"], "bid", r["bid"], "offer", round(r["ask"], 2), "sold into us", r["fn"], "after s", r["ft"] - r["t"])
