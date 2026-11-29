# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9590 coin-windows from 2026-11-10T10:30 to 2026-11-29T20:15 UTC (1332 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **166 of 9590** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6716 | 527 | 511 | 2 | 99.64c | $-6.92 | $-0.14 | needs ~1558 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5463 | 96 | 94 | 0 | 99.79c | $+1.04 | $+0.11 | needs ~1990 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6716 | 287 | 277 | 3 | 99.21c | $-8.89 | $-0.32 | needs ~602 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8140 | 1879 | 1861 | 24 | 98.85c | $-46.13 | $-0.25 | needs ~1157 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5396 | 707 | 690 | 3 | 99.71c | $-17.47 | $-0.25 | needs ~2979 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8016 | 401 | 393 | 3 | 99.00c | $+4.64 | $+0.12 | needs ~357 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3256 | 3237 | 3217 | 230 | 92.78c | $-117.82 | $-0.39 | needs ~450 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6716 | 527 | 497 | 2 | 99.64c | $-33.87 | $-0.07 | needs ~1088 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5463 | 96 | 91 | 0 | 99.79c | $+17.18 | $+0.19 | needs ~1137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6716 | 287 | 252 | 3 | 99.21c | $-97.83 | $-0.38 | needs ~580 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8140 | 1879 | 1817 | 24 | 98.88c | $-464.43 | $-0.26 | needs ~1118 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5396 | 707 | 675 | 3 | 99.72c | $-124.31 | $-0.18 | needs ~1885 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8016 | 401 | 383 | 3 | 99.01c | $+67.44 | $+0.17 | needs ~306 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3256 | 3237 | 3191 | 230 | 92.92c | $-1491.71 | $-0.50 | needs ~491 more bets with no loss |

