# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23378 coin-windows from 2026-11-10T10:30 to 2026-12-29T13:30 UTC (2864 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **341 of 23378** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15987 | 1114 | 1086 | 4 | 99.69c | $-17.73 | $-0.16 | needs ~2789 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12732 | 199 | 196 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2691 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15987 | 529 | 518 | 5 | 99.26c | $-12.91 | $-0.25 | needs ~776 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19611 | 3940 | 3897 | 38 | 98.91c | $+3.01 | $+0.01 | needs ~870 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12527 | 1499 | 1471 | 4 | 99.70c | $-11.57 | $-0.08 | needs ~2640 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19253 | 844 | 831 | 5 | 99.30c | $-1.42 | $-0.02 | needs ~746 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7785 | 7741 | 7698 | 565 | 92.77c | $-414.36 | $-0.58 | needs ~1023 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15987 | 1114 | 1054 | 4 | 99.69c | $-99.65 | $-0.09 | needs ~1732 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12732 | 199 | 188 | 0 | 99.82c | $+30.60 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15987 | 529 | 473 | 5 | 99.25c | $-143.39 | $-0.29 | needs ~754 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19611 | 3940 | 3785 | 38 | 98.93c | $+35.17 | $+0.01 | needs ~783 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12527 | 1499 | 1434 | 4 | 99.71c | $-6.78 | $-0.00 | needs ~1454 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19253 | 844 | 813 | 5 | 99.31c | $+34.19 | $+0.04 | needs ~585 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7785 | 7741 | 7633 | 565 | 92.89c | $-4810.16 | $-0.67 | needs ~1097 more bets with no loss |

