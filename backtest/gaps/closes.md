# Daily closing-price ladders: gold, silver, copper, Brent oil, natural gas (24 Dec 2026, idea 3)

**Verdict: faded. No card.** It looked great on the older days and shrank to almost nothing on the unseen ones.
The rules were written first (`closes_rule.md`). The unseen days (26 Oct on) were scored once.

- **Most it can make a day:** about $0 to $1. Nothing we can count on.
- **Money needed:** $300.
- **Where it stops growing:** not measured, it no longer matters.
- **Bad day:** one lost rung is -$25, and rungs on one ladder can lose together.

Dollars per $100 bet:

| | Wait for a seller (W) | Buy at once, fee paid (B) |
|---|---|---|
| Older days, used for choosing | +$6.69 | +$3.71 |
| **Unseen days** | **+$0.89** (low end of the luck range -$4.25) | **+$0.76** |
| Unseen days, 1c worse a share | -$0.18 | -$0.28 |
| Unseen days, without the best 5 days | -$0.71 | |
| Unseen days, natural gas alone | -$13.36 | |

Stock index ladders failed already on the older days, so their unseen days were never opened. About 150 versions tried.

**Trap:** the first helper read Kalshi's hourly quotes 100 times too small. They were fetched again before any scoring.

Re-run: `python3 gaps/closes_final.py` (data: probe `gap_closes_...`, release `gap-store`).
