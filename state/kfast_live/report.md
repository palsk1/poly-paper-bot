# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24608 coin-windows from 2026-11-10T10:30 to 2026-12-31T07:45 UTC (3001 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **362 of 24608** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16814 | 1146 | 1118 | 4 | 99.69c | $-17.32 | $-0.15 | needs ~2800 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13376 | 201 | 198 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2700 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16814 | 553 | 542 | 5 | 99.27c | $-11.63 | $-0.21 | needs ~766 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20637 | 4083 | 4040 | 40 | 98.90c | $-1.38 | $-0.00 | needs ~931 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13155 | 1543 | 1515 | 4 | 99.70c | $-11.38 | $-0.08 | needs ~2693 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20267 | 870 | 856 | 6 | 99.30c | $-10.05 | $-0.12 | needs ~939 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8136 | 8090 | 8046 | 593 | 92.77c | $-458.02 | $-0.61 | needs ~1097 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16814 | 1146 | 1085 | 4 | 99.70c | $-93.31 | $-0.08 | needs ~1722 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13376 | 201 | 190 | 0 | 99.82c | $+30.87 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16814 | 553 | 495 | 5 | 99.26c | $-130.92 | $-0.26 | needs ~744 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20637 | 4083 | 3921 | 40 | 98.93c | $-5.81 | $-0.00 | needs ~836 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13155 | 1543 | 1476 | 4 | 99.71c | $-1.27 | $-0.00 | needs ~1455 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20267 | 870 | 837 | 6 | 99.32c | $-50.35 | $-0.06 | needs ~754 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8136 | 8090 | 7975 | 593 | 92.88c | $-5268.31 | $-0.70 | needs ~1171 more bets with no loss |

