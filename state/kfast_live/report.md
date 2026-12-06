# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12461 coin-windows from 2026-11-10T10:30 to 2026-12-06T15:45 UTC (1651 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **182 of 12461** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8796 | 630 | 611 | 2 | 99.65c | $-5.46 | $-0.09 | needs ~1612 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7139 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8796 | 330 | 320 | 3 | 99.23c | $-6.06 | $-0.19 | needs ~574 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10619 | 2316 | 2290 | 24 | 98.89c | $-10.49 | $-0.05 | needs ~840 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7026 | 851 | 833 | 3 | 99.71c | $-14.92 | $-0.18 | needs ~2844 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10445 | 471 | 462 | 3 | 99.07c | $+7.62 | $+0.17 | needs ~349 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4091 | 4067 | 4040 | 286 | 92.83c | $-138.80 | $-0.37 | needs ~511 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8796 | 630 | 594 | 2 | 99.66c | $-11.69 | $-0.02 | needs ~1072 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7139 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8796 | 330 | 292 | 3 | 99.22c | $-70.65 | $-0.23 | needs ~554 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10619 | 2316 | 2237 | 24 | 98.92c | $-117.09 | $-0.05 | needs ~812 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7026 | 851 | 811 | 3 | 99.72c | $-87.94 | $-0.11 | needs ~1738 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10445 | 471 | 448 | 3 | 99.08c | $+99.83 | $+0.22 | needs ~291 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4091 | 4067 | 4007 | 286 | 92.97c | $-1809.48 | $-0.48 | needs ~565 more bets with no loss |

