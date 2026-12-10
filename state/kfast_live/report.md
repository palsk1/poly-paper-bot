# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14117 coin-windows from 2026-11-10T10:30 to 2026-12-10T06:30 UTC (1835 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **197 of 14117** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9917 | 670 | 650 | 2 | 99.66c | $-5.16 | $-0.08 | needs ~1667 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8032 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9917 | 346 | 336 | 3 | 99.24c | $-5.24 | $-0.16 | needs ~571 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12002 | 2529 | 2501 | 24 | 98.91c | $+5.42 | $+0.02 | needs ~695 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7897 | 899 | 878 | 3 | 99.72c | $-14.71 | $-0.17 | needs ~2942 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11807 | 502 | 493 | 3 | 99.11c | $+7.83 | $+0.16 | needs ~369 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4606 | 4580 | 4550 | 323 | 92.76c | $-134.29 | $-0.32 | needs ~516 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9917 | 670 | 632 | 2 | 99.67c | $-5.75 | $-0.01 | needs ~1086 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8032 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9917 | 346 | 306 | 3 | 99.23c | $-63.24 | $-0.20 | needs ~552 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12002 | 2529 | 2439 | 24 | 98.95c | $+39.62 | $+0.02 | needs ~664 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7897 | 899 | 854 | 3 | 99.73c | $-82.15 | $-0.10 | needs ~1756 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11807 | 502 | 478 | 3 | 99.13c | $+104.25 | $+0.22 | needs ~302 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4606 | 4580 | 4514 | 323 | 92.91c | $-1835.81 | $-0.43 | needs ~578 more bets with no loss |

