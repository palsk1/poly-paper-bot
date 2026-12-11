# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14576 coin-windows from 2026-11-10T10:30 to 2026-12-11T14:45 UTC (1886 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **202 of 14576** windows. Reading the Kalshi book takes about 146 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10228 | 687 | 667 | 2 | 99.67c | $-5.02 | $-0.08 | needs ~1688 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8268 | 110 | 108 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2241 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10228 | 351 | 341 | 3 | 99.24c | $-4.99 | $-0.15 | needs ~570 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12384 | 2602 | 2573 | 24 | 98.90c | $+15.66 | $+0.06 | needs ~581 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8132 | 923 | 901 | 3 | 99.72c | $-14.38 | $-0.16 | needs ~2935 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12188 | 514 | 504 | 3 | 99.12c | $+8.45 | $+0.17 | needs ~363 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4753 | 4727 | 4697 | 335 | 92.79c | $-164.76 | $-0.38 | needs ~569 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10228 | 687 | 649 | 2 | 99.68c | $-3.01 | $-0.00 | needs ~1090 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8268 | 110 | 105 | 0 | 99.81c | $+18.62 | $+0.18 | needs ~1201 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10228 | 351 | 311 | 3 | 99.24c | $-60.70 | $-0.19 | needs ~551 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12384 | 2602 | 2507 | 24 | 98.93c | $+143.35 | $+0.06 | needs ~548 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8132 | 923 | 877 | 3 | 99.73c | $-76.87 | $-0.09 | needs ~1738 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12188 | 514 | 489 | 3 | 99.13c | $+111.26 | $+0.23 | needs ~294 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4753 | 4727 | 4660 | 335 | 92.93c | $-2157.89 | $-0.49 | needs ~633 more bets with no loss |

