# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25112 coin-windows from 2026-11-10T10:30 to 2027-01-01T05:15 UTC (3057 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **369 of 25112** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17154 | 1162 | 1134 | 4 | 99.69c | $-16.87 | $-0.15 | needs ~2762 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13628 | 202 | 199 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2713 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17154 | 563 | 552 | 5 | 99.26c | $-10.86 | $-0.20 | needs ~754 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21052 | 4140 | 4097 | 40 | 98.90c | $+6.12 | $+0.02 | needs ~851 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13407 | 1565 | 1537 | 4 | 99.71c | $-11.20 | $-0.07 | needs ~2705 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20677 | 889 | 875 | 6 | 99.30c | $-9.20 | $-0.11 | needs ~929 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8288 | 8242 | 8198 | 602 | 92.77c | $-443.34 | $-0.58 | needs ~1078 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17154 | 1162 | 1101 | 4 | 99.70c | $-87.60 | $-0.08 | needs ~1695 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13628 | 202 | 191 | 0 | 99.82c | $+30.96 | $+0.16 | needs ~1240 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17154 | 563 | 505 | 5 | 99.26c | $-123.11 | $-0.24 | needs ~732 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21052 | 4140 | 3975 | 40 | 98.92c | $+70.53 | $+0.02 | needs ~753 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13407 | 1565 | 1498 | 4 | 99.71c | $+2.36 | $+0.00 | needs ~1450 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20677 | 889 | 856 | 6 | 99.32c | $-40.42 | $-0.05 | needs ~742 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8288 | 8242 | 8127 | 602 | 92.88c | $-5124.66 | $-0.67 | needs ~1153 more bets with no loss |

