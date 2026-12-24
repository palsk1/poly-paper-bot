# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20309 coin-windows from 2026-11-10T10:30 to 2026-12-24T15:45 UTC (2523 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **286 of 20309** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13983 | 936 | 909 | 4 | 99.69c | $-21.76 | $-0.24 | needs ~3056 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11179 | 154 | 151 | 0 | 99.80c | $+1.40 | $+0.09 | needs ~2326 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13983 | 462 | 452 | 5 | 99.28c | $-18.54 | $-0.41 | needs ~881 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17097 | 3476 | 3434 | 35 | 98.90c | $-9.83 | $-0.03 | needs ~961 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10993 | 1225 | 1198 | 3 | 99.72c | $-8.77 | $-0.07 | needs ~2549 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16789 | 698 | 685 | 5 | 99.22c | $-4.69 | $-0.07 | needs ~708 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6707 | 6672 | 6631 | 498 | 92.64c | $-389.37 | $-0.63 | needs ~944 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13983 | 936 | 880 | 4 | 99.70c | $-153.22 | $-0.17 | needs ~1959 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11179 | 154 | 146 | 0 | 99.81c | $+25.28 | $+0.17 | needs ~1188 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13983 | 462 | 414 | 5 | 99.28c | $-198.20 | $-0.46 | needs ~861 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17097 | 3476 | 3335 | 35 | 98.93c | $-102.84 | $-0.03 | needs ~894 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10993 | 1225 | 1162 | 3 | 99.72c | $-0.44 | $-0.00 | needs ~1406 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16789 | 698 | 667 | 5 | 99.24c | $-9.62 | $-0.01 | needs ~583 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6707 | 6672 | 6573 | 498 | 92.77c | $-4526.06 | $-0.74 | needs ~1015 more bets with no loss |

