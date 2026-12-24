# The late basketball bid, second round of attacks (24 Dec 2026)

**Verdict: it survives everything we can do on old games. The live test on 25 Dec is still missing.**
The attacks and the pass mark were written down first (`ringer_rule.md`). The rule did not change:
last 12 minutes, the lead is big for the time left, leader at 85c to under 98c, wait 1c in front, hold to the end.

| Attack | Per $100 | Luck range | Passed? |
|---|---|---|---|
| The rule as it is (2,216 bets, 40 lost) | +$1.68 | +$1.17 to +$2.19 | |
| 1. Score 2 minutes old, bid 15 s late, never first in line, a quarter of the shares, all at once | +$1.11 | +$0.40 to +$1.81 | **yes** |
| 1b. The same, and 1c worse a share | +$0.09 | -$0.61 to +$0.78 | about even |
| 2. Just buy at the offer and pay the fee (3,674 bets, 47 lost, 82 would be even) | +$1.00 | +$0.69 to +$1.32 | yes |
| 2b. The same, and 1c worse | +$0.22 | -$0.15 to +$0.60 | about even |
| 3. Count days, not games | +$1.68 | +$1.21 to +$2.16 | **yes** |
| 3b. Without the 10 best days | +$1.47 | +$0.90 to +$2.05 | yes |
| 4. Turn every knob | +$0.38 to +$2.60 | | a slope, no lucky spike |
| 5. Keep the women's summer league (WNBA) in | +$1.47 | +$0.92 to +$2.02 | yes, but WNBA alone -$0.11 on 109 bets |
| 6. Use another game's score | see below | | **yes** |
| 7. Real order books and score, live | | | 25 Dec |

**Buying at the offer is the best news here.** The profit does not hang on our place in the line.

## The fake score (attack 6)

If any price of 85c+ late in a game made money, the score would add nothing. So each game got a random other game's score at the same clock.
30 fakes: on average -$0.49 per $100, the best one +$0.52. The real score: +$1.56. **None of the fakes came close.**
Without asking for the score at all: -$0.50 per $100 on 8,732 bets. At the same prices the real rule pays: +$0.16.
So it is the score that finds the good bets.

Two things to know. My first version of this test was wrong and made the fake look better than the real thing (+$2.63): it lined games up by when they really ended,
which nobody knows during a game. I fixed that and ran it again. A first try of the fixed version, two rounds without swapping home and away, gave -$0.15 and +$1.07.
In this test the real score uses only minutes where the rule can bid, so it shows 2,006 bets and +$1.56.

## Weak spots

- One cent worse on every share eats nearly all of it when everything else is bad too.
- April to June loses (14 bets). November 2025 and March 2026 made almost nothing (+$0.35, +$0.32).
- Longest stretch without a new high: 18 March to 7 November. Deepest fall -$100 at $25 a game.
- About 40 losses in 2,216 bets. One lost bet eats roughly 30 won ones.

## The numbers for Jan (rough)

- **Most it makes a day:** about $2 on average, about $3.50 in the busy season, nothing in summer (at $25 a game).
- **Money needed:** $300.
- **Where it stops growing:** about $250 a game, a rough guess.
- **Bad day:** -$45.

Re-run: `gaps/ringer.py harsh | now | days | knobs | sports | fake 30`, one at a time.
