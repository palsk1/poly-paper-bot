# Soccer draws, redone on every game (24 Dec 2026)

**Verdict: the lead was never real. Buying the draw a day before loses about $10 per $100.**
The rule and the main question were written down first (`draws_rule.md`). Tool: `gaps/draws.py`.

## What was wrong

Our old history (+$5.60 per $100 on 4,538 bets) used games whose draw market ended up with $3,000+ traded.
But a draw market gets busy *because* the game is level near the end. So the list was full of games that ended level.
You can't know that a day before.

## The honest replay

Every plain soccer match on Polymarket, 1 Sep 2025 to 23 Dec 2026: 29,152 games, 24,104 with a draw at 15 to under 50c a day before.
Price = the chart one hour later, plus the extra cost shown, plus the fee.

| | Bets | Draws per 100 games | Per $100 | Luck range |
|---|---|---|---|---|
| All games, no extra cost | 24,104 | 25.8 (price said 26.1) | -$3.08 | -$4.87 to -$1.30 |
| **All games, 2c extra (the main question)** | 24,104 | 25.8 | **-$10.17** | -$11.82 to -$8.53 |
| Before 15 Feb 2026 (never used before) | 4,261 | 25.8 | -$9.60 | -$13.54 to -$5.66 |
| From 10 Nov 2026 | 3,452 | 26.3 | -$6.22 | -$10.70 to -$1.74 |
| **Only the old list ($3,000+ in the end)** | 11,629 | 29.7 | **+$4.68** | +$2.18 to +$7.18 |
| Draw market under $1,000 in the end | 8,270 | 20.8 | -$28.87 | |
| Draw market $50,000+ in the end | 1,913 | 33.7 | +$22.05 | |

The old list brings the old profit right back. That is the whole lead. The draw price itself is simply fair.
All 16 months are behind, and so is every price group.

Real first buys in 2,000 random games: 726 bets in the price band, +$2.57 per $100, luck range -$7.76 to +$12.90. Too few to say anything by itself.
In 935 of 1,661 games nobody bought the draw in the first 12 hours. The first buyer paid about 0.7c more than the chart, so 2c extra is a bit harsh.
Even with no extra cost at all the big test loses.

## And the live card?

`soccer_draw` picks its bets before the games, so its own numbers are honest: +$5.31 per $100 on 1,177 bets, luck range -$2.75 to +$13.37.
That is ahead, but zero sits well inside the range. With this history gone, luck is the likelier story.
The games it bought come out at +$0.29 in this replay, the games it skipped at -$9.31. It skips games where the real offer is far above the listed price.
That gap is not proven either.

**Advice:** no real money. Take it off the 1 January list. The card can keep running on paper, it costs nothing.

## Traps

- Never pick sports games by how much was traded in the end.
- Polymarket's price history ends with the final result (1.00 or 0.00), stamped up to 12 hours *before* the kick-off on older games. Drop the last point.
- Games before about 20 September only have a price every 3 or 12 hours. The two halves agree (-$10.16 and -$10.18).
- 773 games had no price history and 1,827 had no price at that hour. They are left out.
