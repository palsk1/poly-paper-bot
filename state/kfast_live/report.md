# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24887 coin-windows from 2026-11-10T10:30 to 2026-12-31T20:15 UTC (3032 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **366 of 24887** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17002 | 1154 | 1126 | 4 | 99.69c | $-17.24 | $-0.15 | needs ~2806 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13510 | 201 | 198 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2700 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17002 | 554 | 543 | 5 | 99.27c | $-11.58 | $-0.21 | needs ~766 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20867 | 4105 | 4062 | 40 | 98.90c | $+2.71 | $+0.01 | needs ~885 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13292 | 1549 | 1521 | 4 | 99.71c | $-11.38 | $-0.07 | needs ~2703 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20497 | 878 | 864 | 6 | 99.30c | $-9.94 | $-0.12 | needs ~944 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8217 | 8171 | 8127 | 599 | 92.75c | $-453.10 | $-0.60 | needs ~1090 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17002 | 1154 | 1093 | 4 | 99.70c | $-91.86 | $-0.08 | needs ~1722 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13510 | 201 | 190 | 0 | 99.82c | $+30.87 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17002 | 554 | 496 | 5 | 99.26c | $-130.37 | $-0.25 | needs ~744 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20867 | 4105 | 3940 | 40 | 98.92c | $+35.56 | $+0.01 | needs ~788 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13292 | 1549 | 1482 | 4 | 99.71c | $-0.73 | $-0.00 | needs ~1457 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20497 | 878 | 845 | 6 | 99.32c | $-48.66 | $-0.06 | needs ~757 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8217 | 8171 | 8056 | 599 | 92.87c | $-5222.38 | $-0.69 | needs ~1164 more bets with no loss |

