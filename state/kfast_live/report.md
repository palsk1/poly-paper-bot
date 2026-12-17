# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16322 coin-windows from 2026-11-10T10:30 to 2026-12-17T02:15 UTC (2080 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **233 of 16322** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11377 | 768 | 744 | 4 | 99.68c | $-23.93 | $-0.32 | needs ~2941 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9181 | 135 | 132 | 0 | 99.80c | $+1.33 | $+0.10 | needs ~2149 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11377 | 388 | 378 | 5 | 99.25c | $-22.68 | $-0.60 | needs ~908 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13805 | 2887 | 2853 | 29 | 98.87c | $+1.79 | $+0.01 | needs ~757 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9028 | 1024 | 1000 | 3 | 99.72c | $-12.39 | $-0.12 | needs ~2775 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13576 | 581 | 570 | 4 | 99.11c | $+3.87 | $+0.07 | needs ~461 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5387 | 5359 | 5323 | 388 | 92.68c | $-218.18 | $-0.44 | needs ~659 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11377 | 768 | 722 | 4 | 99.68c | $-186.67 | $-0.26 | needs ~1975 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9181 | 135 | 128 | 0 | 99.80c | $+23.12 | $+0.18 | needs ~1151 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11377 | 388 | 343 | 5 | 99.25c | $-239.07 | $-0.67 | needs ~884 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13805 | 2887 | 2774 | 29 | 98.90c | $+3.06 | $+0.00 | needs ~715 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9028 | 1024 | 973 | 3 | 99.72c | $-50.45 | $-0.05 | needs ~1615 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13576 | 581 | 553 | 4 | 99.13c | $+67.23 | $+0.12 | needs ~381 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5387 | 5359 | 5277 | 388 | 92.82c | $-2760.52 | $-0.56 | needs ~726 more bets with no loss |

