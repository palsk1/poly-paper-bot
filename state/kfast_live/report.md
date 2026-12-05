# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11471 coin-windows from 2026-11-10T10:30 to 2026-12-05T02:30 UTC (1541 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11471** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8067 | 607 | 588 | 2 | 99.65c | $-5.69 | $-0.10 | needs ~1585 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6550 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8067 | 312 | 302 | 3 | 99.21c | $-7.03 | $-0.23 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9772 | 2176 | 2154 | 24 | 98.87c | $-19.29 | $-0.09 | needs ~911 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6455 | 805 | 787 | 3 | 99.71c | $-15.19 | $-0.19 | needs ~2750 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9608 | 454 | 445 | 3 | 99.03c | $+7.55 | $+0.17 | needs ~338 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3824 | 3801 | 3777 | 268 | 92.90c | $-161.13 | $-0.46 | needs ~542 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8067 | 607 | 572 | 2 | 99.66c | $-15.74 | $-0.03 | needs ~1068 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6550 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8067 | 312 | 276 | 3 | 99.21c | $-79.69 | $-0.28 | needs ~558 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9772 | 2176 | 2103 | 24 | 98.90c | $-204.84 | $-0.10 | needs ~884 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6455 | 805 | 768 | 3 | 99.71c | $-94.24 | $-0.12 | needs ~1718 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9608 | 454 | 432 | 3 | 99.05c | $+97.73 | $+0.22 | needs ~284 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3824 | 3801 | 3747 | 268 | 93.04c | $-1993.31 | $-0.57 | needs ~593 more bets with no loss |

