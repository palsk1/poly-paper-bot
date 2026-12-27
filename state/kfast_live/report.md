# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22055 coin-windows from 2026-11-10T10:30 to 2026-12-27T07:45 UTC (2717 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **322 of 22055** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15130 | 1052 | 1024 | 4 | 99.68c | $-18.63 | $-0.18 | needs ~2785 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12069 | 186 | 183 | 0 | 99.81c | $+1.52 | $+0.08 | needs ~2583 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15130 | 505 | 494 | 5 | 99.25c | $-14.28 | $-0.29 | needs ~787 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18533 | 3756 | 3713 | 36 | 98.90c | $+6.48 | $+0.02 | needs ~810 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11877 | 1414 | 1386 | 4 | 99.69c | $-12.52 | $-0.09 | needs ~2621 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18197 | 794 | 781 | 5 | 99.27c | $-1.93 | $-0.02 | needs ~717 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7341 | 7302 | 7260 | 527 | 92.74c | $-316.33 | $-0.47 | needs ~862 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15130 | 1052 | 994 | 4 | 99.69c | $-113.00 | $-0.11 | needs ~1757 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12069 | 186 | 177 | 0 | 99.82c | $+29.18 | $+0.16 | needs ~1227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15130 | 505 | 452 | 5 | 99.25c | $-156.63 | $-0.33 | needs ~766 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18533 | 3756 | 3607 | 36 | 98.93c | $+66.79 | $+0.02 | needs ~732 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11877 | 1414 | 1349 | 4 | 99.70c | $-22.77 | $-0.02 | needs ~1484 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18197 | 794 | 763 | 5 | 99.28c | $+25.36 | $+0.03 | needs ~571 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7341 | 7302 | 7198 | 527 | 92.87c | $-3814.30 | $-0.57 | needs ~934 more bets with no loss |

