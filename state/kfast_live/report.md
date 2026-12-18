# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16871 coin-windows from 2026-11-10T10:30 to 2026-12-18T04:30 UTC (2141 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **242 of 16871** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11708 | 781 | 757 | 4 | 99.68c | $-23.78 | $-0.31 | needs ~2958 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9427 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11708 | 392 | 382 | 5 | 99.25c | $-22.46 | $-0.59 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14245 | 2964 | 2930 | 30 | 98.87c | $-1.65 | $-0.01 | needs ~805 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9264 | 1040 | 1016 | 3 | 99.71c | $-11.72 | $-0.12 | needs ~2679 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14003 | 591 | 580 | 4 | 99.12c | $+4.18 | $+0.07 | needs ~461 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5578 | 5548 | 5511 | 400 | 92.65c | $-190.70 | $-0.37 | needs ~620 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11708 | 781 | 734 | 4 | 99.69c | $-184.16 | $-0.25 | needs ~1977 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9427 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11708 | 392 | 347 | 5 | 99.25c | $-236.78 | $-0.66 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14245 | 2964 | 2847 | 30 | 98.90c | $-30.28 | $-0.01 | needs ~760 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9264 | 1040 | 983 | 3 | 99.72c | $-43.00 | $-0.04 | needs ~1558 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14003 | 591 | 563 | 4 | 99.14c | $+70.96 | $+0.12 | needs ~381 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5578 | 5548 | 5463 | 400 | 92.79c | $-2504.91 | $-0.49 | needs ~689 more bets with no loss |

