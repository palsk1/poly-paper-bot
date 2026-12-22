# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18824 coin-windows from 2026-11-10T10:30 to 2026-12-22T08:15 UTC (2358 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **267 of 18824** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13013 | 878 | 852 | 4 | 99.69c | $-22.50 | $-0.26 | needs ~3022 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10428 | 148 | 145 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2304 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13013 | 438 | 428 | 5 | 99.27c | $-19.97 | $-0.47 | needs ~895 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15876 | 3253 | 3215 | 32 | 98.90c | $-0.89 | $-0.00 | needs ~839 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10250 | 1156 | 1131 | 3 | 99.71c | $-9.38 | $-0.08 | needs ~2512 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15596 | 654 | 642 | 5 | 99.18c | $-5.05 | $-0.08 | needs ~674 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6211 | 6177 | 6137 | 458 | 92.67c | $-348.02 | $-0.61 | needs ~872 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13013 | 878 | 823 | 4 | 99.69c | $-164.41 | $-0.20 | needs ~1961 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10428 | 148 | 140 | 0 | 99.81c | $+24.48 | $+0.17 | needs ~1181 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13013 | 438 | 391 | 5 | 99.27c | $-211.85 | $-0.52 | needs ~872 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15876 | 3253 | 3122 | 32 | 98.93c | $-18.04 | $-0.01 | needs ~783 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10250 | 1156 | 1095 | 3 | 99.72c | $-11.63 | $-0.01 | needs ~1422 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15596 | 654 | 624 | 5 | 99.20c | $-16.56 | $-0.03 | needs ~563 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6211 | 6177 | 6079 | 458 | 92.80c | $-4106.87 | $-0.72 | needs ~943 more bets with no loss |

