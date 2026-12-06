# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12623 coin-windows from 2026-11-10T10:30 to 2026-12-06T22:30 UTC (1669 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **184 of 12623** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8900 | 640 | 620 | 2 | 99.66c | $-5.40 | $-0.09 | needs ~1625 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7220 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8900 | 334 | 324 | 3 | 99.23c | $-5.86 | $-0.18 | needs ~573 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10753 | 2344 | 2318 | 24 | 98.90c | $-9.37 | $-0.04 | needs ~835 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7107 | 860 | 841 | 3 | 99.71c | $-14.86 | $-0.18 | needs ~2855 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10575 | 474 | 465 | 3 | 99.07c | $+7.65 | $+0.17 | needs ~351 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4153 | 4129 | 4101 | 292 | 92.83c | $-158.03 | $-0.41 | needs ~542 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8900 | 640 | 603 | 2 | 99.66c | $-10.25 | $-0.02 | needs ~1074 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7220 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8900 | 334 | 295 | 3 | 99.22c | $-69.09 | $-0.23 | needs ~553 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10753 | 2344 | 2264 | 24 | 98.93c | $-105.75 | $-0.05 | needs ~807 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7107 | 860 | 819 | 3 | 99.72c | $-86.59 | $-0.10 | needs ~1738 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10575 | 474 | 451 | 3 | 99.09c | $+100.29 | $+0.22 | needs ~292 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4153 | 4129 | 4068 | 292 | 92.98c | $-2012.25 | $-0.53 | needs ~598 more bets with no loss |

