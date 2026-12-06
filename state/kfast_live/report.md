# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12416 coin-windows from 2026-11-10T10:30 to 2026-12-06T14:30 UTC (1646 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **182 of 12416** windows. Reading the Kalshi book takes about 142 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8764 | 630 | 611 | 2 | 99.65c | $-5.46 | $-0.09 | needs ~1612 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7111 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8764 | 330 | 320 | 3 | 99.23c | $-6.06 | $-0.19 | needs ~574 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10583 | 2313 | 2287 | 24 | 98.89c | $-10.66 | $-0.05 | needs ~842 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6996 | 848 | 830 | 3 | 99.71c | $-14.93 | $-0.18 | needs ~2836 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10409 | 470 | 461 | 3 | 99.06c | $+7.62 | $+0.17 | needs ~349 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4079 | 4055 | 4029 | 286 | 92.84c | $-151.14 | $-0.40 | needs ~532 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8764 | 630 | 594 | 2 | 99.66c | $-11.69 | $-0.02 | needs ~1072 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7111 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8764 | 330 | 292 | 3 | 99.22c | $-70.65 | $-0.23 | needs ~554 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10583 | 2313 | 2234 | 24 | 98.92c | $-118.79 | $-0.05 | needs ~814 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6996 | 848 | 808 | 3 | 99.72c | $-88.30 | $-0.11 | needs ~1736 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10409 | 470 | 447 | 3 | 99.08c | $+99.74 | $+0.22 | needs ~290 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4079 | 4055 | 3996 | 286 | 92.99c | $-1929.87 | $-0.51 | needs ~585 more bets with no loss |

