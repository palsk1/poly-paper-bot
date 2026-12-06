# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12308 coin-windows from 2026-11-10T10:30 to 2026-12-06T08:15 UTC (1634 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **181 of 12308** windows. Reading the Kalshi book takes about 142 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8683 | 627 | 608 | 2 | 99.65c | $-5.50 | $-0.09 | needs ~1610 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7046 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8683 | 327 | 317 | 3 | 99.22c | $-6.21 | $-0.19 | needs ~574 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10491 | 2299 | 2273 | 24 | 98.89c | $-11.97 | $-0.05 | needs ~854 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6932 | 844 | 826 | 3 | 99.71c | $-14.97 | $-0.18 | needs ~2832 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10317 | 470 | 461 | 3 | 99.06c | $+7.62 | $+0.17 | needs ~349 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4049 | 4025 | 3999 | 286 | 92.83c | $-166.57 | $-0.45 | needs ~554 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8683 | 627 | 591 | 2 | 99.66c | $-12.33 | $-0.02 | needs ~1072 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7046 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8683 | 327 | 290 | 3 | 99.22c | $-71.76 | $-0.24 | needs ~555 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10491 | 2299 | 2220 | 24 | 98.92c | $-131.09 | $-0.06 | needs ~825 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6932 | 844 | 804 | 3 | 99.72c | $-88.95 | $-0.11 | needs ~1735 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10317 | 470 | 447 | 3 | 99.08c | $+99.74 | $+0.22 | needs ~290 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4049 | 4025 | 3967 | 286 | 92.97c | $-2080.66 | $-0.56 | needs ~607 more bets with no loss |

