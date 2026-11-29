# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9149 coin-windows from 2026-11-10T10:30 to 2026-11-29T02:30 UTC (1283 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **155 of 9149** windows. Reading the Kalshi book takes about 140 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6408 | 494 | 479 | 2 | 99.63c | $-7.67 | $-0.16 | needs ~1576 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5216 | 89 | 87 | 0 | 99.80c | $+0.88 | $+0.10 | needs ~2193 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6408 | 256 | 246 | 3 | 99.19c | $-10.59 | $-0.43 | needs ~604 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7770 | 1775 | 1758 | 24 | 98.82c | $-51.54 | $-0.30 | needs ~1174 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5145 | 652 | 635 | 3 | 99.71c | $-18.49 | $-0.29 | needs ~3041 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7652 | 372 | 365 | 2 | 99.06c | $+10.16 | $+0.28 | needs ~272 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3092 | 3075 | 3056 | 215 | 92.81c | $-85.57 | $-0.30 | needs ~396 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6408 | 494 | 466 | 2 | 99.64c | $-43.34 | $-0.09 | needs ~1111 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5216 | 89 | 84 | 0 | 99.80c | $+15.07 | $+0.18 | needs ~1210 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6408 | 256 | 222 | 3 | 99.18c | $-114.82 | $-0.50 | needs ~582 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7770 | 1775 | 1716 | 24 | 98.85c | $-520.52 | $-0.30 | needs ~1141 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5145 | 652 | 623 | 3 | 99.72c | $-137.81 | $-0.22 | needs ~1937 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7652 | 372 | 357 | 2 | 99.07c | $+121.17 | $+0.34 | needs ~227 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3092 | 3075 | 3033 | 215 | 92.94c | $-1145.02 | $-0.40 | needs ~433 more bets with no loss |

