# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20579 coin-windows from 2026-11-10T10:30 to 2026-12-25T02:45 UTC (2553 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **289 of 20579** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14162 | 940 | 913 | 4 | 99.69c | $-21.73 | $-0.24 | needs ~3063 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11324 | 154 | 151 | 0 | 99.80c | $+1.40 | $+0.09 | needs ~2326 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14162 | 462 | 452 | 5 | 99.28c | $-18.54 | $-0.41 | needs ~881 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17329 | 3520 | 3478 | 35 | 98.90c | $-5.71 | $-0.02 | needs ~920 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11141 | 1244 | 1217 | 3 | 99.72c | $-8.70 | $-0.07 | needs ~2578 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17019 | 712 | 699 | 5 | 99.23c | $-4.23 | $-0.06 | needs ~708 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6791 | 6754 | 6713 | 503 | 92.66c | $-393.75 | $-0.63 | needs ~955 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14162 | 940 | 884 | 4 | 99.70c | $-152.59 | $-0.17 | needs ~1960 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11324 | 154 | 146 | 0 | 99.81c | $+25.28 | $+0.17 | needs ~1188 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14162 | 462 | 414 | 5 | 99.28c | $-198.20 | $-0.46 | needs ~861 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17329 | 3520 | 3379 | 35 | 98.93c | $-60.88 | $-0.02 | needs ~853 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11141 | 1244 | 1181 | 3 | 99.72c | $+1.83 | $+0.00 | needs ~1409 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17019 | 712 | 681 | 5 | 99.24c | $-3.91 | $-0.01 | needs ~580 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6791 | 6754 | 6655 | 503 | 92.78c | $-4569.31 | $-0.73 | needs ~1026 more bets with no loss |

