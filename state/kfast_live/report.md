# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16781 coin-windows from 2026-11-10T10:30 to 2026-12-17T19:45 UTC (2131 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **239 of 16781** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11651 | 778 | 754 | 4 | 99.68c | $-23.79 | $-0.32 | needs ~2948 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9383 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11651 | 391 | 381 | 5 | 99.25c | $-22.51 | $-0.59 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14175 | 2952 | 2918 | 30 | 98.87c | $-2.92 | $-0.01 | needs ~818 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9221 | 1037 | 1013 | 3 | 99.71c | $-11.74 | $-0.12 | needs ~2675 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13934 | 588 | 577 | 4 | 99.12c | $+4.12 | $+0.07 | needs ~460 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5545 | 5515 | 5478 | 399 | 92.66c | $-210.64 | $-0.41 | needs ~650 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11651 | 778 | 731 | 4 | 99.68c | $-184.52 | $-0.25 | needs ~1974 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9383 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11651 | 391 | 346 | 5 | 99.25c | $-237.28 | $-0.66 | needs ~882 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14175 | 2952 | 2835 | 30 | 98.90c | $-43.46 | $-0.02 | needs ~773 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9221 | 1037 | 981 | 3 | 99.72c | $-43.43 | $-0.04 | needs ~1558 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13934 | 588 | 560 | 4 | 99.13c | $+70.21 | $+0.12 | needs ~380 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5545 | 5515 | 5430 | 399 | 92.80c | $-2699.33 | $-0.53 | needs ~718 more bets with no loss |

