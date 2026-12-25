"""Sealed score of backtest/gaps/temp_rule.md, exactly as written. Research only."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exam, temp_score as SC, temp_sim as T
P, S = SC.rows("pick"), SC.rows("sealed")
print(len({r["d"] for r in P}), "picking days", len({r["d"] for r in S}), "sealed days", min(r["d"] for r in S), max(r["d"] for r in S))
for n, R in (("picking", P), ("SEALED", S), ("all", P + S)):
    T.line(R, n + " main", SC.MAIN); T.line(R, n + " second", SC.base)
for k in ("high", "low"):
    T.line(S, "sealed main " + k, lambda r: SC.MAIN(r) and r["kind"] == k)
for m in sorted({r["d"][:7] for r in S}):
    T.line([r for r in S if r["d"][:7] == m], m, SC.MAIN)
T.line([r for r in P + S if r["d"] >= "2026-08-14"], "since Weather Company", SC.MAIN)
for u in (25, 50):
    T.line(S, f"sealed ${u}", SC.MAIN, u)
SC.bank(S, SC.MAIN); SC.bank(P + S, SC.MAIN)
b = T.bets(P + S, SC.MAIN)
c = exam.score([{"ev": x["ev"], "t": x["t"], "cost": x["stake"], "pay": x["stake"] + x["pnl"]} for x in b], "Kalshi daily temperature, wait late", tries=75, src="gaps/temp.py", log=False)
