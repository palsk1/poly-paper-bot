# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9239 coin-windows from 2026-11-10T10:30 to 2026-11-29T05:45 UTC (1293 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **159 of 9239** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6467 | 505 | 490 | 2 | 99.63c | $-7.35 | $-0.15 | needs ~1559 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5259 | 92 | 90 | 0 | 99.78c | $+1.03 | $+0.11 | needs ~1924 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6467 | 272 | 262 | 3 | 99.20c | $-9.71 | $-0.37 | needs ~603 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7844 | 1807 | 1789 | 24 | 98.83c | $-50.39 | $-0.28 | needs ~1178 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5189 | 666 | 649 | 3 | 99.71c | $-18.04 | $-0.28 | needs ~2967 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7725 | 381 | 373 | 3 | 98.96c | $+4.21 | $+0.11 | needs ~347 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3133 | 3114 | 3095 | 218 | 92.81c | $-90.90 | $-0.31 | needs ~406 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6467 | 505 | 476 | 2 | 99.64c | $-39.72 | $-0.08 | needs ~1099 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5259 | 92 | 87 | 0 | 99.79c | $+16.73 | $+0.19 | needs ~1120 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6467 | 272 | 237 | 3 | 99.19c | $-106.28 | $-0.43 | needs ~581 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7844 | 1807 | 1747 | 24 | 98.86c | $-508.51 | $-0.29 | needs ~1143 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5189 | 666 | 636 | 3 | 99.72c | $-132.61 | $-0.21 | needs ~1895 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7725 | 381 | 365 | 3 | 98.98c | $+61.91 | $+0.17 | needs ~302 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3133 | 3114 | 3070 | 218 | 92.95c | $-1199.37 | $-0.42 | needs ~443 more bets with no loss |

