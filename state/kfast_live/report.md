# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12353 coin-windows from 2026-11-10T10:30 to 2026-12-06T09:30 UTC (1639 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **182 of 12353** windows. Reading the Kalshi book takes about 142 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8707 | 629 | 610 | 2 | 99.65c | $-5.46 | $-0.09 | needs ~1609 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7062 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8707 | 328 | 318 | 3 | 99.23c | $-6.16 | $-0.19 | needs ~574 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10525 | 2310 | 2284 | 24 | 98.89c | $-10.72 | $-0.05 | needs ~841 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6948 | 846 | 828 | 3 | 99.71c | $-14.94 | $-0.18 | needs ~2831 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10351 | 470 | 461 | 3 | 99.06c | $+7.62 | $+0.17 | needs ~349 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4072 | 4048 | 4022 | 286 | 92.85c | $-155.98 | $-0.42 | needs ~539 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8707 | 629 | 593 | 2 | 99.66c | $-11.78 | $-0.02 | needs ~1071 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7062 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8707 | 328 | 291 | 3 | 99.22c | $-71.26 | $-0.24 | needs ~555 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10525 | 2310 | 2231 | 24 | 98.92c | $-119.39 | $-0.05 | needs ~813 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6948 | 846 | 806 | 3 | 99.72c | $-88.57 | $-0.11 | needs ~1735 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10351 | 470 | 447 | 3 | 99.08c | $+99.74 | $+0.22 | needs ~290 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4072 | 4048 | 3989 | 286 | 92.99c | $-1975.71 | $-0.53 | needs ~592 more bets with no loss |

