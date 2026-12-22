# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18554 coin-windows from 2026-11-10T10:30 to 2026-12-22T00:00 UTC (2328 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **264 of 18554** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12815 | 861 | 835 | 4 | 99.69c | $-22.90 | $-0.27 | needs ~3051 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10271 | 143 | 140 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2242 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12815 | 431 | 421 | 5 | 99.27c | $-20.43 | $-0.48 | needs ~901 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15642 | 3218 | 3180 | 32 | 98.89c | $-2.82 | $-0.01 | needs ~854 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10096 | 1138 | 1113 | 3 | 99.71c | $-9.53 | $-0.09 | needs ~2498 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15364 | 642 | 630 | 5 | 99.17c | $-5.15 | $-0.08 | needs ~665 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6136 | 6102 | 6062 | 453 | 92.65c | $-337.47 | $-0.60 | needs ~852 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12815 | 861 | 806 | 4 | 99.69c | $-169.53 | $-0.21 | needs ~1982 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10271 | 143 | 135 | 0 | 99.81c | $+23.94 | $+0.18 | needs ~1168 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12815 | 431 | 384 | 5 | 99.27c | $-216.59 | $-0.54 | needs ~878 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15642 | 3218 | 3088 | 32 | 98.92c | $-38.34 | $-0.01 | needs ~800 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10096 | 1138 | 1077 | 3 | 99.72c | $-14.49 | $-0.01 | needs ~1423 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15364 | 642 | 612 | 5 | 99.19c | $-18.56 | $-0.03 | needs ~557 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6136 | 6102 | 6004 | 453 | 92.78c | $-3998.59 | $-0.71 | needs ~922 more bets with no loss |

