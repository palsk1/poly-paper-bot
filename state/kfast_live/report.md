# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11831 coin-windows from 2026-11-10T10:30 to 2026-12-05T17:45 UTC (1581 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11831** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8342 | 617 | 598 | 2 | 99.65c | $-5.67 | $-0.09 | needs ~1609 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6776 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8342 | 322 | 312 | 3 | 99.22c | $-6.53 | $-0.21 | needs ~577 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10087 | 2225 | 2200 | 24 | 98.88c | $-17.55 | $-0.08 | needs ~904 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6672 | 824 | 806 | 3 | 99.71c | $-15.15 | $-0.19 | needs ~2807 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9919 | 459 | 450 | 3 | 99.04c | $+7.58 | $+0.17 | needs ~341 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3913 | 3890 | 3865 | 277 | 92.85c | $-175.10 | $-0.49 | needs ~564 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8342 | 617 | 581 | 2 | 99.66c | $-14.74 | $-0.03 | needs ~1075 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6776 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8342 | 322 | 286 | 3 | 99.22c | $-74.69 | $-0.25 | needs ~558 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10087 | 2225 | 2149 | 24 | 98.91c | $-187.30 | $-0.09 | needs ~876 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6672 | 824 | 786 | 3 | 99.71c | $-92.33 | $-0.12 | needs ~1734 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9919 | 459 | 437 | 3 | 99.06c | $+98.45 | $+0.22 | needs ~286 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3913 | 3890 | 3834 | 277 | 93.00c | $-2150.95 | $-0.60 | needs ~616 more bets with no loss |

