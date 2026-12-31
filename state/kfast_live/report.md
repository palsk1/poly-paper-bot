# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24734 coin-windows from 2026-11-10T10:30 to 2026-12-31T16:00 UTC (3015 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **364 of 24734** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16909 | 1148 | 1120 | 4 | 99.69c | $-17.32 | $-0.15 | needs ~2805 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13442 | 201 | 198 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2700 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16909 | 553 | 542 | 5 | 99.27c | $-11.63 | $-0.21 | needs ~766 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20750 | 4086 | 4043 | 40 | 98.90c | $-1.16 | $-0.00 | needs ~929 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13226 | 1545 | 1517 | 4 | 99.70c | $-11.38 | $-0.08 | needs ~2696 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20380 | 873 | 859 | 6 | 99.30c | $-10.04 | $-0.12 | needs ~942 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8157 | 8111 | 8067 | 596 | 92.76c | $-471.60 | $-0.63 | needs ~1117 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16909 | 1148 | 1087 | 4 | 99.70c | $-93.13 | $-0.08 | needs ~1724 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13442 | 201 | 190 | 0 | 99.82c | $+30.87 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16909 | 553 | 495 | 5 | 99.26c | $-130.92 | $-0.26 | needs ~744 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20750 | 4086 | 3924 | 40 | 98.93c | $-3.56 | $-0.00 | needs ~833 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13226 | 1545 | 1478 | 4 | 99.71c | $-1.09 | $-0.00 | needs ~1456 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20380 | 873 | 840 | 6 | 99.32c | $-49.99 | $-0.06 | needs ~756 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8157 | 8111 | 7996 | 596 | 92.88c | $-5406.42 | $-0.72 | needs ~1192 more bets with no loss |

