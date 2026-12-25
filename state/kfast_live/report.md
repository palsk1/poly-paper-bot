# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20759 coin-windows from 2026-11-10T10:30 to 2026-12-25T11:15 UTC (2573 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **291 of 20759** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14291 | 951 | 924 | 4 | 99.70c | $-21.73 | $-0.24 | needs ~3100 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11425 | 156 | 153 | 0 | 99.81c | $+1.40 | $+0.09 | needs ~2357 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14291 | 467 | 457 | 5 | 99.28c | $-18.29 | $-0.40 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17481 | 3539 | 3496 | 35 | 98.90c | $-2.94 | $-0.01 | needs ~889 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11244 | 1260 | 1233 | 3 | 99.72c | $-8.47 | $-0.07 | needs ~2570 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17167 | 721 | 708 | 5 | 99.24c | $-4.24 | $-0.06 | needs ~718 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6844 | 6807 | 6766 | 505 | 92.66c | $-376.35 | $-0.60 | needs ~930 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14291 | 951 | 895 | 4 | 99.70c | $-151.60 | $-0.17 | needs ~1973 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11425 | 156 | 148 | 0 | 99.81c | $+25.46 | $+0.17 | needs ~1194 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14291 | 467 | 419 | 5 | 99.28c | $-195.70 | $-0.45 | needs ~860 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17481 | 3539 | 3397 | 35 | 98.93c | $-32.50 | $-0.01 | needs ~821 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11244 | 1260 | 1197 | 3 | 99.73c | $+5.50 | $+0.00 | needs ~1396 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17167 | 721 | 690 | 5 | 99.25c | $-3.24 | $-0.00 | needs ~586 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6844 | 6807 | 6708 | 505 | 92.78c | $-4395.60 | $-0.70 | needs ~1001 more bets with no loss |

