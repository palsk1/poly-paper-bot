# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 13406 coin-windows from 2026-11-10T10:30 to 2026-12-08T14:45 UTC (1756 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **193 of 13406** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9461 | 658 | 638 | 2 | 99.66c | $-5.22 | $-0.08 | needs ~1645 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7673 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9461 | 341 | 331 | 3 | 99.24c | $-5.49 | $-0.17 | needs ~572 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11414 | 2437 | 2411 | 24 | 98.90c | $-1.10 | $-0.00 | needs ~755 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7549 | 886 | 867 | 3 | 99.72c | $-14.72 | $-0.17 | needs ~2909 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11236 | 492 | 483 | 3 | 99.10c | $+7.78 | $+0.16 | needs ~362 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4378 | 4353 | 4325 | 309 | 92.78c | $-154.79 | $-0.38 | needs ~542 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9461 | 658 | 620 | 2 | 99.67c | $-7.38 | $-0.01 | needs ~1080 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7673 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9461 | 341 | 301 | 3 | 99.23c | $-65.74 | $-0.21 | needs ~552 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11414 | 2437 | 2353 | 24 | 98.94c | $-24.33 | $-0.01 | needs ~727 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7549 | 886 | 844 | 3 | 99.72c | $-83.25 | $-0.10 | needs ~1751 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11236 | 492 | 468 | 3 | 99.11c | $+102.89 | $+0.22 | needs ~298 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4378 | 4353 | 4291 | 309 | 92.92c | $-2011.76 | $-0.50 | needs ~602 more bets with no loss |

