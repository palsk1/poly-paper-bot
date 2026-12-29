# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23171 coin-windows from 2026-11-10T10:30 to 2026-12-29T06:00 UTC (2841 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **337 of 23171** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15858 | 1102 | 1074 | 4 | 99.69c | $-17.94 | $-0.17 | needs ~2795 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12637 | 197 | 194 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2663 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15858 | 527 | 516 | 5 | 99.26c | $-13.09 | $-0.25 | needs ~779 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19451 | 3915 | 3872 | 38 | 98.90c | $+1.58 | $+0.00 | needs ~882 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12439 | 1483 | 1455 | 4 | 99.70c | $-11.65 | $-0.08 | needs ~2623 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19096 | 839 | 826 | 5 | 99.30c | $-1.43 | $-0.02 | needs ~742 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7705 | 7663 | 7620 | 560 | 92.77c | $-420.58 | $-0.59 | needs ~1031 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15858 | 1102 | 1043 | 4 | 99.69c | $-102.56 | $-0.10 | needs ~1741 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12637 | 197 | 187 | 0 | 99.82c | $+30.49 | $+0.16 | needs ~1235 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15858 | 527 | 471 | 5 | 99.26c | $-145.19 | $-0.30 | needs ~757 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19451 | 3915 | 3761 | 38 | 98.93c | $+20.33 | $+0.01 | needs ~796 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12439 | 1483 | 1418 | 4 | 99.70c | $-8.94 | $-0.01 | needs ~1453 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19096 | 839 | 808 | 5 | 99.31c | $+33.72 | $+0.04 | needs ~583 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7705 | 7663 | 7556 | 560 | 92.89c | $-4864.90 | $-0.69 | needs ~1105 more bets with no loss |

