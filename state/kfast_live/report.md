# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24869 coin-windows from 2026-11-10T10:30 to 2026-12-31T19:45 UTC (3030 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **366 of 24869** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16991 | 1153 | 1125 | 4 | 99.69c | $-17.26 | $-0.15 | needs ~2807 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13502 | 201 | 198 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2700 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16991 | 554 | 543 | 5 | 99.27c | $-11.58 | $-0.21 | needs ~766 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20853 | 4101 | 4058 | 40 | 98.90c | $+2.64 | $+0.01 | needs ~885 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13285 | 1548 | 1520 | 4 | 99.71c | $-11.38 | $-0.07 | needs ~2702 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20483 | 877 | 863 | 6 | 99.30c | $-9.94 | $-0.12 | needs ~943 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8209 | 8163 | 8119 | 599 | 92.76c | $-461.33 | $-0.61 | needs ~1102 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16991 | 1153 | 1092 | 4 | 99.70c | $-92.13 | $-0.08 | needs ~1723 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13502 | 201 | 190 | 0 | 99.82c | $+30.87 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16991 | 554 | 496 | 5 | 99.26c | $-130.37 | $-0.25 | needs ~744 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20853 | 4101 | 3937 | 40 | 98.92c | $+34.82 | $+0.01 | needs ~789 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13285 | 1548 | 1481 | 4 | 99.71c | $-0.82 | $-0.00 | needs ~1457 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20483 | 877 | 844 | 6 | 99.32c | $-48.75 | $-0.06 | needs ~756 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8209 | 8163 | 8048 | 599 | 92.88c | $-5304.09 | $-0.70 | needs ~1177 more bets with no loss |

