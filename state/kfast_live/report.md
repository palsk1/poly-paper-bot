# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17213 coin-windows from 2026-11-10T10:30 to 2026-12-18T23:30 UTC (2179 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **247 of 17213** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11959 | 787 | 763 | 4 | 99.68c | $-23.76 | $-0.31 | needs ~2977 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9632 | 139 | 136 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2195 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11959 | 399 | 389 | 5 | 99.26c | $-22.11 | $-0.57 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14540 | 2999 | 2965 | 30 | 98.88c | $+0.83 | $+0.00 | needs ~784 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9468 | 1051 | 1027 | 3 | 99.71c | $-11.47 | $-0.11 | needs ~2656 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14296 | 597 | 585 | 4 | 99.12c | $+4.45 | $+0.08 | needs ~458 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5662 | 5632 | 5595 | 411 | 92.62c | $-228.54 | $-0.44 | needs ~677 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11959 | 787 | 738 | 4 | 99.69c | $-183.59 | $-0.25 | needs ~1982 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9632 | 139 | 131 | 0 | 99.80c | $+23.49 | $+0.18 | needs ~1158 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11959 | 399 | 354 | 5 | 99.26c | $-233.28 | $-0.64 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14540 | 2999 | 2878 | 30 | 98.91c | $-4.85 | $-0.00 | needs ~736 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9468 | 1051 | 994 | 3 | 99.72c | $-39.87 | $-0.04 | needs ~1543 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14296 | 597 | 568 | 4 | 99.14c | $+73.85 | $+0.13 | needs ~377 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5662 | 5632 | 5544 | 411 | 92.76c | $-2890.07 | $-0.56 | needs ~746 more bets with no loss |

