# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12956 coin-windows from 2026-11-10T10:30 to 2026-12-07T08:30 UTC (1706 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **187 of 12956** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9158 | 647 | 627 | 2 | 99.66c | $-5.37 | $-0.09 | needs ~1639 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7435 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9158 | 335 | 325 | 3 | 99.23c | $-5.81 | $-0.18 | needs ~573 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11048 | 2384 | 2358 | 24 | 98.90c | $-5.75 | $-0.02 | needs ~800 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7325 | 878 | 859 | 3 | 99.72c | $-14.75 | $-0.17 | needs ~2889 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10865 | 481 | 472 | 3 | 99.08c | $+7.68 | $+0.16 | needs ~356 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4231 | 4206 | 4178 | 294 | 92.84c | $-130.76 | $-0.34 | needs ~504 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9158 | 647 | 610 | 2 | 99.67c | $-9.40 | $-0.02 | needs ~1079 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7435 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9158 | 335 | 296 | 3 | 99.22c | $-68.59 | $-0.22 | needs ~553 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11048 | 2384 | 2301 | 24 | 98.93c | $-69.19 | $-0.03 | needs ~770 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7325 | 878 | 836 | 3 | 99.72c | $-84.24 | $-0.10 | needs ~1746 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10865 | 481 | 457 | 3 | 99.10c | $+101.10 | $+0.22 | needs ~294 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4231 | 4206 | 4145 | 294 | 92.99c | $-1749.80 | $-0.45 | needs ~561 more bets with no loss |

