# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20624 coin-windows from 2026-11-10T10:30 to 2026-12-25T07:00 UTC (2558 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **289 of 20624** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14184 | 945 | 918 | 4 | 99.69c | $-21.73 | $-0.24 | needs ~3079 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11341 | 156 | 153 | 0 | 99.81c | $+1.40 | $+0.09 | needs ~2357 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14184 | 463 | 453 | 5 | 99.28c | $-18.49 | $-0.41 | needs ~881 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17357 | 3521 | 3479 | 35 | 98.89c | $-3.41 | $-0.01 | needs ~891 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11157 | 1251 | 1224 | 3 | 99.72c | $-8.48 | $-0.07 | needs ~2553 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17044 | 717 | 704 | 5 | 99.23c | $-4.25 | $-0.06 | needs ~714 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6816 | 6779 | 6738 | 504 | 92.67c | $-392.12 | $-0.62 | needs ~954 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14184 | 945 | 889 | 4 | 99.70c | $-152.14 | $-0.17 | needs ~1966 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11341 | 156 | 148 | 0 | 99.81c | $+25.46 | $+0.17 | needs ~1194 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14184 | 463 | 415 | 5 | 99.28c | $-197.70 | $-0.46 | needs ~861 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17357 | 3521 | 3380 | 35 | 98.92c | $-37.62 | $-0.01 | needs ~824 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11157 | 1251 | 1188 | 3 | 99.72c | $+4.60 | $+0.00 | needs ~1393 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17044 | 717 | 686 | 5 | 99.25c | $-3.64 | $-0.01 | needs ~584 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6816 | 6779 | 6680 | 504 | 92.79c | $-4552.02 | $-0.73 | needs ~1025 more bets with no loss |

