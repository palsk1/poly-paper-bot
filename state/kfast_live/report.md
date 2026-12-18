# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16943 coin-windows from 2026-11-10T10:30 to 2026-12-18T05:45 UTC (2149 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **242 of 16943** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11770 | 782 | 758 | 4 | 99.68c | $-23.77 | $-0.31 | needs ~2959 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9482 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11770 | 393 | 383 | 5 | 99.25c | $-22.41 | $-0.58 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14313 | 2972 | 2937 | 30 | 98.87c | $-1.34 | $-0.00 | needs ~803 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9323 | 1046 | 1022 | 3 | 99.71c | $-11.69 | $-0.11 | needs ~2688 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14070 | 591 | 580 | 4 | 99.12c | $+4.18 | $+0.07 | needs ~461 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5587 | 5557 | 5519 | 400 | 92.66c | $-188.39 | $-0.37 | needs ~617 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11770 | 782 | 735 | 4 | 99.69c | $-184.02 | $-0.25 | needs ~1978 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9482 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11770 | 393 | 348 | 5 | 99.25c | $-236.28 | $-0.66 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14313 | 2972 | 2853 | 30 | 98.91c | $-27.24 | $-0.01 | needs ~757 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9323 | 1046 | 988 | 3 | 99.72c | $-42.26 | $-0.04 | needs ~1558 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14070 | 591 | 563 | 4 | 99.14c | $+70.96 | $+0.12 | needs ~381 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5587 | 5557 | 5471 | 400 | 92.80c | $-2482.00 | $-0.48 | needs ~685 more bets with no loss |

