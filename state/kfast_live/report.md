# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19526 coin-windows from 2026-11-10T10:30 to 2026-12-23T09:00 UTC (2436 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **276 of 19526** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 222 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13484 | 898 | 872 | 4 | 99.69c | $-22.20 | $-0.25 | needs ~3026 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10798 | 149 | 146 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2320 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13484 | 448 | 438 | 5 | 99.27c | $-19.33 | $-0.44 | needs ~888 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16466 | 3351 | 3311 | 34 | 98.90c | $-11.43 | $-0.03 | needs ~967 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10619 | 1187 | 1162 | 3 | 99.71c | $-9.10 | $-0.08 | needs ~2532 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16173 | 673 | 660 | 5 | 99.20c | $-4.89 | $-0.07 | needs ~688 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6418 | 6383 | 6343 | 475 | 92.64c | $-357.43 | $-0.60 | needs ~889 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13484 | 898 | 843 | 4 | 99.70c | $-160.06 | $-0.19 | needs ~1956 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10798 | 149 | 141 | 0 | 99.81c | $+24.57 | $+0.17 | needs ~1184 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13484 | 448 | 401 | 5 | 99.27c | $-205.70 | $-0.50 | needs ~866 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16466 | 3351 | 3216 | 34 | 98.93c | $-121.72 | $-0.04 | needs ~906 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10619 | 1187 | 1126 | 3 | 99.72c | $-6.44 | $-0.01 | needs ~1416 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16173 | 673 | 642 | 5 | 99.21c | $-13.41 | $-0.02 | needs ~570 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6418 | 6383 | 6285 | 475 | 92.77c | $-4201.39 | $-0.71 | needs ~959 more bets with no loss |

