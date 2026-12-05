# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11759 coin-windows from 2026-11-10T10:30 to 2026-12-05T12:30 UTC (1573 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11759** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8286 | 617 | 598 | 2 | 99.65c | $-5.67 | $-0.09 | needs ~1609 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6726 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8286 | 321 | 311 | 3 | 99.22c | $-6.58 | $-0.21 | needs ~577 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10023 | 2215 | 2191 | 24 | 98.88c | $-17.70 | $-0.08 | needs ~903 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6622 | 822 | 804 | 3 | 99.71c | $-15.15 | $-0.19 | needs ~2800 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9857 | 459 | 450 | 3 | 99.04c | $+7.58 | $+0.17 | needs ~341 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3897 | 3874 | 3849 | 273 | 92.87c | $-151.85 | $-0.42 | needs ~528 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8286 | 617 | 581 | 2 | 99.66c | $-14.74 | $-0.03 | needs ~1075 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6726 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8286 | 321 | 285 | 3 | 99.22c | $-75.19 | $-0.26 | needs ~558 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10023 | 2215 | 2140 | 24 | 98.91c | $-189.19 | $-0.09 | needs ~876 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6622 | 822 | 784 | 3 | 99.71c | $-92.51 | $-0.12 | needs ~1731 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9857 | 459 | 437 | 3 | 99.06c | $+98.45 | $+0.22 | needs ~286 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3897 | 3874 | 3818 | 273 | 93.01c | $-1917.69 | $-0.54 | needs ~580 more bets with no loss |

