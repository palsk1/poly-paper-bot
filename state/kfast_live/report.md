# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9014 coin-windows from 2026-11-10T10:30 to 2026-11-28T22:45 UTC (1268 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **152 of 9014** windows. Reading the Kalshi book takes about 138 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6322 | 481 | 466 | 2 | 99.63c | $-8.04 | $-0.17 | needs ~1595 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5155 | 88 | 86 | 0 | 99.80c | $+0.88 | $+0.10 | needs ~2168 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6322 | 247 | 237 | 3 | 99.18c | $-11.14 | $-0.47 | needs ~606 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7660 | 1740 | 1723 | 24 | 98.81c | $-54.81 | $-0.32 | needs ~1202 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5084 | 637 | 620 | 3 | 99.71c | $-18.61 | $-0.30 | needs ~3007 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7543 | 358 | 351 | 2 | 99.05c | $+9.13 | $+0.26 | needs ~283 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3033 | 3017 | 2998 | 212 | 92.78c | $-86.03 | $-0.31 | needs ~393 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6322 | 481 | 453 | 2 | 99.64c | $-47.78 | $-0.10 | needs ~1126 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5155 | 88 | 83 | 0 | 99.80c | $+14.98 | $+0.18 | needs ~1204 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6322 | 247 | 215 | 3 | 99.17c | $-119.87 | $-0.54 | needs ~585 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7660 | 1740 | 1682 | 24 | 98.84c | $-553.32 | $-0.33 | needs ~1169 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5084 | 637 | 608 | 3 | 99.72c | $-140.18 | $-0.23 | needs ~1928 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7543 | 358 | 343 | 2 | 99.07c | $+110.28 | $+0.32 | needs ~239 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3033 | 3017 | 2975 | 212 | 92.91c | $-1145.45 | $-0.41 | needs ~429 more bets with no loss |

