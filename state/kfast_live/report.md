# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19477 coin-windows from 2026-11-10T10:30 to 2026-12-23T04:45 UTC (2431 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **276 of 19477** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 222 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13463 | 897 | 871 | 4 | 99.69c | $-22.24 | $-0.26 | needs ~3031 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10791 | 149 | 146 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2320 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13463 | 447 | 437 | 5 | 99.27c | $-19.38 | $-0.44 | needs ~888 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16427 | 3335 | 3295 | 34 | 98.90c | $-13.82 | $-0.04 | needs ~993 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10602 | 1182 | 1157 | 3 | 99.71c | $-9.13 | $-0.08 | needs ~2525 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16138 | 672 | 659 | 5 | 99.20c | $-4.95 | $-0.08 | needs ~689 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6394 | 6359 | 6319 | 475 | 92.63c | $-367.82 | $-0.62 | needs ~903 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13463 | 897 | 842 | 4 | 99.70c | $-160.51 | $-0.19 | needs ~1959 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10791 | 149 | 141 | 0 | 99.81c | $+24.57 | $+0.17 | needs ~1184 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13463 | 447 | 400 | 5 | 99.27c | $-206.20 | $-0.50 | needs ~866 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16427 | 3335 | 3201 | 34 | 98.93c | $-145.96 | $-0.05 | needs ~933 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10602 | 1182 | 1120 | 3 | 99.72c | $-7.10 | $-0.01 | needs ~1414 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16138 | 672 | 641 | 5 | 99.21c | $-14.05 | $-0.02 | needs ~571 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6394 | 6359 | 6261 | 475 | 92.76c | $-4305.20 | $-0.73 | needs ~973 more bets with no loss |

