# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15305 coin-windows from 2026-11-10T10:30 to 2026-12-14T02:30 UTC (1967 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **217 of 15305** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10700 | 739 | 716 | 3 | 99.67c | $-14.19 | $-0.20 | needs ~2294 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8651 | 130 | 127 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2067 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10700 | 376 | 366 | 4 | 99.25c | $-13.40 | $-0.36 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12966 | 2745 | 2713 | 26 | 98.89c | $+12.50 | $+0.05 | needs ~630 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8505 | 980 | 957 | 3 | 99.71c | $-12.61 | $-0.13 | needs ~2702 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12754 | 551 | 541 | 3 | 99.14c | $+10.36 | $+0.19 | needs ~346 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5047 | 5021 | 4988 | 360 | 92.74c | $-195.63 | $-0.42 | needs ~620 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10700 | 739 | 696 | 3 | 99.68c | $-91.46 | $-0.13 | needs ~1522 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8651 | 130 | 124 | 0 | 99.80c | $+22.76 | $+0.18 | needs ~1135 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10700 | 376 | 334 | 4 | 99.25c | $-145.34 | $-0.42 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12966 | 2745 | 2640 | 26 | 98.92c | $+110.91 | $+0.04 | needs ~593 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8505 | 980 | 932 | 3 | 99.72c | $-55.98 | $-0.06 | needs ~1606 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12754 | 551 | 525 | 3 | 99.15c | $+132.35 | $+0.25 | needs ~274 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5047 | 5021 | 4948 | 360 | 92.88c | $-2493.81 | $-0.54 | needs ~687 more bets with no loss |

