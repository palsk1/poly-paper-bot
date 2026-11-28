# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 8861 coin-windows from 2026-11-10T10:30 to 2026-11-28T16:30 UTC (1251 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **148 of 8861** windows. Reading the Kalshi book takes about 139 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6222 | 472 | 457 | 2 | 99.64c | $-8.57 | $-0.19 | needs ~1659 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5073 | 86 | 84 | 0 | 99.80c | $+0.85 | $+0.10 | needs ~2181 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6222 | 243 | 233 | 3 | 99.19c | $-11.73 | $-0.50 | needs ~623 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7530 | 1700 | 1683 | 24 | 98.80c | $-57.34 | $-0.34 | needs ~1214 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5004 | 626 | 610 | 3 | 99.71c | $-18.87 | $-0.31 | needs ~3043 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7415 | 345 | 338 | 2 | 99.03c | $+8.91 | $+0.27 | needs ~277 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 2975 | 2959 | 2940 | 209 | 92.72c | $-80.00 | $-0.29 | needs ~379 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6222 | 472 | 444 | 2 | 99.65c | $-53.61 | $-0.12 | needs ~1166 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5073 | 86 | 81 | 0 | 99.80c | $+14.61 | $+0.18 | needs ~1206 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6222 | 243 | 212 | 3 | 99.19c | $-125.35 | $-0.57 | needs ~603 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7530 | 1700 | 1643 | 24 | 98.83c | $-578.07 | $-0.35 | needs ~1180 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5004 | 626 | 598 | 3 | 99.72c | $-143.49 | $-0.24 | needs ~1951 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7415 | 345 | 330 | 2 | 99.04c | $+107.17 | $+0.32 | needs ~235 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 2975 | 2959 | 2918 | 209 | 92.86c | $-1082.29 | $-0.40 | needs ~415 more bets with no loss |

