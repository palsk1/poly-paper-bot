# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16538 coin-windows from 2026-11-10T10:30 to 2026-12-17T12:15 UTC (2104 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **238 of 16538** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11500 | 773 | 749 | 4 | 99.68c | $-23.84 | $-0.32 | needs ~2940 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9277 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11500 | 390 | 380 | 5 | 99.25c | $-22.56 | $-0.59 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13982 | 2923 | 2889 | 30 | 98.87c | $-6.35 | $-0.02 | needs ~853 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9114 | 1030 | 1006 | 3 | 99.71c | $-11.77 | $-0.12 | needs ~2662 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13745 | 585 | 574 | 4 | 99.12c | $+3.89 | $+0.07 | needs ~463 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5463 | 5435 | 5399 | 393 | 92.67c | $-208.78 | $-0.41 | needs ~646 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11500 | 773 | 726 | 4 | 99.68c | $-185.43 | $-0.25 | needs ~1972 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9277 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11500 | 390 | 345 | 5 | 99.25c | $-237.83 | $-0.67 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13982 | 2923 | 2808 | 30 | 98.91c | $-78.05 | $-0.03 | needs ~809 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9114 | 1030 | 977 | 3 | 99.72c | $-44.22 | $-0.04 | needs ~1558 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13745 | 585 | 557 | 4 | 99.13c | $+67.77 | $+0.12 | needs ~383 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5463 | 5435 | 5351 | 393 | 92.81c | $-2675.14 | $-0.53 | needs ~714 more bets with no loss |

