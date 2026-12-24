# Late in a live basketball game, wait on the side that is far enough ahead (24 Dec 2026)

**Verdict: rule W (waiting) PASSES all six marks. Rule B (buying now) FAILS.** Nothing is built. Paper only until Jan says otherwise.

- **Most it can make a day:** about $2.50 on a night with games at $25 a game (about $2 a calendar day, nothing in summer).
- **Money needed:** $300. The most out at once was $327, so 4 bets in 14 months would have been skipped.
- **Where it stops growing:** about $250 a game (roughly $15 a night, needs about $3,000). Above that our own order would move the price. Rough guess.
- **Bad day:** -$45 at $25 a game (two lost games). A lost game costs the whole $25, a won one brings about 90 cents.

## The rule (W)

Kalshi winner markets for NBA, men's college and women's college basketball.
Once a minute, in the last 12 minutes on the game clock, take the side Kalshi prices over 50c. Bid only when:
its best buy order is 85c up to under 98c, and the cushion is 3.0 or more.
Cushion = points ahead / (2.0 NBA, 1.75 men's, 1.9 women's x square root of (minutes left + 0.25)).
Example: 12 points ahead with 4 minutes left in the NBA is 2.9, so no bid. 13 points is 3.2, so bid.
Bid 1c in front when there is room, else join the best buy order. The bid stands one minute, then we look again.
Up to $25 a game, one side, held to the end.

Who loses? People who cash out a nearly sure win early. In busy games the price already knows the score.
But over 85c it treats a safe lead and a shaky lead too much alike.

## Results, dollars per $100 bet

| Rule W | Games bet | Lost | Per $100 | Luck range |
|---|---|---|---|---|
| Picking dates | 1,485 | 24 | +$1.82 | +$1.23 to +$2.42 |
| **Sealed dates** | 654 | 14 | **+$1.59** | +$0.60 to +$2.58 |
| All | 2,139 | 38 | +$1.75 | +$1.24 to +$2.27 |
| All, first half / second half | | | +$2.01 / +$1.50 | |
| All, paying 1c more | | | +$0.72 | +$0.21 to +$1.23 |
| All, without the best 5 games | | | +$1.72 | +$1.20 to +$2.23 |
| Same bid, no cushion asked (control) | 8,898 | 755 | -$0.33 | -$0.88 to +$0.22 |
| Same bid, only cushions under 3 | 8,681 | 754 | -$0.39 | -$0.95 to +$0.17 |

By league, all dates: NBA +$2.17 (235 bets), men's +$1.42 (1,460), women's +$2.67 (444). All ahead alone.
Sealed: NBA +$0.78 (63 bets, 2 lost), men's +$1.74, women's +$1.48. This season so far: 364 bets, 6 lost, every league ahead.
The shared exam says "Looks real", worst case per $100 +$0.55.

Rule B (women's only, buy at the sell offer, cushion 2.5+): picking dates +$2.02, sealed dates **-$0.27** on 589 bets. Dropped.
It fails mark (a). It looked just as good as W before the sealed dates were opened.

## Attacks on rule W

- **Never first in line.** Counting only contracts sold below our price: +$1.63 (+$1.08 to +$2.19), sealed +$1.65, 1c more +$0.60.
  Getting only half of those: +$1.56. This is the number to believe: about $2.40 a night.
- **Contracts really there.** Sold below our price in the bid minutes, middle game: 679. NBA about 6,000, men's 800, women's 110.
  In three women's games in ten it was under 40, so women's games fill only small bets.
- **Buyers get the bad ones.** 38 of the 2,139 games we bought were lost, against 9 of the 1,679 we bid on and missed. That is in the results.
- **Older score.** 30 seconds old +$1.97, 60 seconds +$1.75, 120 seconds +$1.75. No race.
- **Other cushions** (all dates, so only a look): 2.5 +$0.92, 2.75 +$1.15, 3.25 +$2.02, 3.5 +$1.93. A slope, not one lucky spot.
- **Bigger bets:** $100 a game +$1.63, $250 +$1.50, $1,000 +$1.26 (strict line: $1.47, $1.34, $1.13).
- **Weak spot:** March to June 2026 made about -$20 in total. The money came from November to February. The playoffs and
  the college tournaments may be priced better.

## How late are the score feeds? (live recording 23-24 Dec, 100 minutes, 286 scores in 8 games)

Kalshi's own live score shows a basket a middle 4 seconds after ESPN's time stamp for the play. ESPN's scoreboard: 18 seconds.
Real trades start moving about when the play is stamped. By 4 seconds half of the first minute's move is done, by 20 seconds four fifths.
So there is no speed trick. The replay uses a 60-second-old score, far slower than either feed.

## Backward look

- The 38 losses: 30 had a cushion of 3.0 to 3.3, just over the bar. 18 came in the last minute, with 3 to 7 points in hand.
- Asking for 6+ points as well: +$1.93 against +$1.75. Not added, it was found by looking.

## Other sports

First look on 1-minute prices, picking dates only: cushion 2.5+: NHL +$0.14 (494 bets), NFL -$1.48 (96), college football
-$0.24 (109), WNBA -$1.52 (94). Cushion 3+: NHL -$0.21, NFL +$2.61 (56 bets, luck), college football -$0.35, WNBA -$1.80. Nothing there. Sealed dates not opened for these.

## Versions and traps

- About 370 versions looked at, both helpers together.
- The first control locked the side with knowledge of how the game went on, and showed +$1.86. Fixed before the sealed dates were opened. Real answer: -$0.23.
- 1-minute prices alone flatter a waiting bid in thin games: women's 90-95c showed +$7 that way, real trades less. Use trade lists.
- The first helper could have scored the sealed dates. No saved sign that it did.
- 2 NBA preseason games are left out because ESPN's winner and Kalshi's disagree. About 170 games have no readable trade list or price.

## Not checked

- Live order books. Our place in line is guessed from trades, never seen. Only a paper card can settle that.
- NHL and football on real trade lists, halves, team totals and player ladders.

## Re-run

`STORE_TAG=gap-store GITHUB_REPOSITORY=palsk1/poly-paper-bot python3 store.py pull bt_cache/gap_late`, then `python3 store.py pull bt_cache/stg/<league>`,
`python3 gaps/late_final.py sealed` (both rules), `gaps/late_check.py` (attacks), `gaps/late_delay.py` and `gaps/late_lead.py nba ncaamb` (feed delay),
`gaps/late_rungs.py` (spreads and totals). Rules as written beforehand: `backtest/gaps/late_rule.md`.

## Rule P, the same bid on point spreads: PASSES on games never seen before

Rule S (spreads and totals together) lost 42 cents per $100, because totals lose. Spreads alone looked good there, so rule P
(spreads only, nothing else changed) was written down, and then new games were fetched for it.

| Rule P, $25 a rung | Rungs bet | Games | Rungs lost | Per $100 | Luck range |
|---|---|---|---|---|---|
| Old games (found here) | 215 | 128 | 2 | +$3.85 | +$3.42 to +$4.27 |
| **New games (sealed)** | 532 | 312 | 7 | **+$2.21** | +$1.09 to +$3.34 |
| New, first half / second half | | | | +$2.99 / +$1.44 | |
| New, paying 1c more | 532 | 312 | 7 | +$1.18 | +$0.06 to +$2.30 |
| New, never first in line | 437 | 268 | 7 | +$2.06 | +$0.71 to +$3.41 |
| New, without the best 5 games | 506 | 307 | 7 | +$2.00 | +$0.82 to +$3.18 |
| All | 747 | 440 | 9 | +$2.69 | +$1.88 to +$3.51 |
| All, no cushion asked (control) | 2,543 | 1,156 | 95 | +$1.69 | +$0.69 to +$2.69 |

About one game in four or five gives a bet, 1.7 rungs in each. Several rungs of one game can lose together: most out in one game $172,
worst day -$37. Weak spots: the first half of the new games made twice the second half, and never first in line plus 1c more
leaves +$1.03 (-$0.31 to +$2.37). Women's college has only 7 games with a bet. Run: `python3 gaps/late_p.py`.
