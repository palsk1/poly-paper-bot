# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25067 coin-windows from 2026-11-10T10:30 to 2027-01-01T04:00 UTC (3052 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **369 of 25067** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17126 | 1161 | 1133 | 4 | 99.69c | $-16.87 | $-0.15 | needs ~2760 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13609 | 202 | 199 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2713 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17126 | 560 | 549 | 5 | 99.26c | $-11.01 | $-0.20 | needs ~755 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21013 | 4130 | 4087 | 40 | 98.90c | $+4.58 | $+0.01 | needs ~868 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13387 | 1562 | 1534 | 4 | 99.71c | $-11.28 | $-0.07 | needs ~2712 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20642 | 887 | 873 | 6 | 99.30c | $-9.21 | $-0.11 | needs ~927 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8274 | 8228 | 8184 | 602 | 92.76c | $-447.03 | $-0.59 | needs ~1083 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17126 | 1161 | 1100 | 4 | 99.70c | $-87.69 | $-0.08 | needs ~1694 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13609 | 202 | 191 | 0 | 99.82c | $+30.96 | $+0.16 | needs ~1240 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17126 | 560 | 502 | 5 | 99.26c | $-124.61 | $-0.24 | needs ~733 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21013 | 4130 | 3965 | 40 | 98.92c | $+55.03 | $+0.01 | needs ~770 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13387 | 1562 | 1495 | 4 | 99.71c | $+1.35 | $+0.00 | needs ~1454 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20642 | 887 | 854 | 6 | 99.32c | $-40.69 | $-0.05 | needs ~741 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8274 | 8228 | 8113 | 602 | 92.88c | $-5162.14 | $-0.68 | needs ~1157 more bets with no loss |

