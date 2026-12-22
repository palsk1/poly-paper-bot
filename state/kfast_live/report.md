# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19229 coin-windows from 2026-11-10T10:30 to 2026-12-22T21:45 UTC (2403 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **271 of 19229** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 222 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13273 | 886 | 860 | 4 | 99.69c | $-22.49 | $-0.26 | needs ~3048 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10632 | 149 | 146 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2320 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13273 | 440 | 430 | 5 | 99.27c | $-19.87 | $-0.46 | needs ~895 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16210 | 3300 | 3261 | 33 | 98.90c | $-6.10 | $-0.02 | needs ~902 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10453 | 1170 | 1145 | 3 | 99.71c | $-9.21 | $-0.08 | needs ~2513 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15924 | 665 | 652 | 5 | 99.19c | $-4.99 | $-0.08 | needs ~682 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6331 | 6297 | 6257 | 469 | 92.65c | $-363.30 | $-0.62 | needs ~896 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13273 | 886 | 831 | 4 | 99.70c | $-163.60 | $-0.19 | needs ~1970 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10632 | 149 | 141 | 0 | 99.81c | $+24.57 | $+0.17 | needs ~1184 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13273 | 440 | 393 | 5 | 99.27c | $-210.85 | $-0.52 | needs ~872 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16210 | 3300 | 3168 | 33 | 98.93c | $-69.53 | $-0.02 | needs ~844 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10453 | 1170 | 1109 | 3 | 99.72c | $-8.81 | $-0.01 | needs ~1415 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15924 | 665 | 634 | 5 | 99.21c | $-15.04 | $-0.02 | needs ~567 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6331 | 6297 | 6199 | 469 | 92.78c | $-4259.11 | $-0.73 | needs ~967 more bets with no loss |

