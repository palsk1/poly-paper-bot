# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 13496 coin-windows from 2026-11-10T10:30 to 2026-12-08T17:15 UTC (1766 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **193 of 13496** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9509 | 658 | 638 | 2 | 99.66c | $-5.22 | $-0.08 | needs ~1645 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7710 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9509 | 341 | 331 | 3 | 99.24c | $-5.49 | $-0.17 | needs ~572 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11481 | 2447 | 2421 | 24 | 98.90c | $-0.74 | $-0.00 | needs ~754 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7585 | 888 | 869 | 3 | 99.72c | $-14.72 | $-0.17 | needs ~2916 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11301 | 493 | 484 | 3 | 99.10c | $+7.79 | $+0.16 | needs ~363 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4415 | 4390 | 4362 | 312 | 92.75c | $-148.93 | $-0.37 | needs ~533 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9509 | 658 | 620 | 2 | 99.67c | $-7.38 | $-0.01 | needs ~1080 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7710 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9509 | 341 | 301 | 3 | 99.23c | $-65.74 | $-0.21 | needs ~552 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11481 | 2447 | 2361 | 24 | 98.94c | $-21.01 | $-0.01 | needs ~723 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7585 | 888 | 845 | 3 | 99.72c | $-83.15 | $-0.10 | needs ~1751 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11301 | 493 | 469 | 3 | 99.12c | $+103.07 | $+0.22 | needs ~298 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4415 | 4390 | 4326 | 312 | 92.90c | $-1956.31 | $-0.48 | needs ~591 more bets with no loss |

