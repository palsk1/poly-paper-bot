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
exam.score([{"ev": x["ev"], "t": x["t"], "cost": x["stake"], "pnl": x["pnl"]} for x in b], "KXRAIN wait on No", tries=28, src="gaps/temp_rain.py", log=False)
