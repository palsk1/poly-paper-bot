# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19436 coin-windows from 2026-11-10T10:30 to 2026-12-23T06:30 UTC (2426 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **275 of 19436** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 222 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13426 | 896 | 870 | 4 | 99.69c | $-22.23 | $-0.26 | needs ~3025 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10755 | 149 | 146 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2320 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13426 | 446 | 436 | 5 | 99.27c | $-19.43 | $-0.44 | needs ~888 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16388 | 3334 | 3295 | 34 | 98.90c | $-13.72 | $-0.04 | needs ~993 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10573 | 1179 | 1154 | 3 | 99.71c | $-9.14 | $-0.08 | needs ~2521 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16099 | 671 | 658 | 5 | 99.20c | $-4.96 | $-0.08 | needs ~688 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6390 | 6355 | 6315 | 474 | 92.63c | $-361.38 | $-0.61 | needs ~893 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13426 | 896 | 841 | 4 | 99.70c | $-160.51 | $-0.19 | needs ~1957 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10755 | 149 | 141 | 0 | 99.81c | $+24.57 | $+0.17 | needs ~1184 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13426 | 446 | 399 | 5 | 99.27c | $-206.70 | $-0.50 | needs ~866 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16388 | 3334 | 3201 | 34 | 98.93c | $-144.93 | $-0.05 | needs ~933 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10573 | 1179 | 1118 | 3 | 99.72c | $-7.48 | $-0.01 | needs ~1415 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16099 | 671 | 640 | 5 | 99.21c | $-14.23 | $-0.02 | needs ~570 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6390 | 6355 | 6257 | 474 | 92.76c | $-4241.19 | $-0.72 | needs ~963 more bets with no loss |

