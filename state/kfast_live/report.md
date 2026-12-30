# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24305 coin-windows from 2026-11-10T10:30 to 2026-12-30T22:15 UTC (2967 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **357 of 24305** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16590 | 1141 | 1113 | 4 | 99.69c | $-17.36 | $-0.16 | needs ~2794 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13188 | 201 | 198 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2700 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16590 | 546 | 535 | 5 | 99.26c | $-11.98 | $-0.22 | needs ~768 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20371 | 4048 | 4005 | 40 | 98.90c | $-4.71 | $-0.01 | needs ~965 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12979 | 1529 | 1501 | 4 | 99.70c | $-11.39 | $-0.08 | needs ~2669 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20002 | 864 | 850 | 6 | 99.30c | $-10.10 | $-0.12 | needs ~934 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8066 | 8021 | 7977 | 590 | 92.77c | $-476.81 | $-0.64 | needs ~1124 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16590 | 1141 | 1080 | 4 | 99.70c | $-94.07 | $-0.09 | needs ~1721 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13188 | 201 | 190 | 0 | 99.82c | $+30.87 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16590 | 546 | 488 | 5 | 99.26c | $-134.42 | $-0.27 | needs ~746 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20371 | 4048 | 3887 | 40 | 98.93c | $-39.97 | $-0.01 | needs ~869 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12979 | 1529 | 1462 | 4 | 99.71c | $-2.62 | $-0.00 | needs ~1451 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20002 | 864 | 831 | 6 | 99.31c | $-51.34 | $-0.06 | needs ~752 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8066 | 8021 | 7907 | 590 | 92.89c | $-5448.70 | $-0.74 | needs ~1198 more bets with no loss |

