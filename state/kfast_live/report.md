# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15863 coin-windows from 2026-11-10T10:30 to 2026-12-16T06:00 UTC (2029 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **226 of 15863** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11062 | 751 | 727 | 3 | 99.67c | $-14.12 | $-0.19 | needs ~2315 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8936 | 132 | 129 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2100 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11062 | 383 | 373 | 4 | 99.25c | $-13.05 | $-0.35 | needs ~734 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13426 | 2827 | 2795 | 26 | 98.88c | $+22.15 | $+0.08 | needs ~531 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8792 | 1006 | 982 | 3 | 99.72c | $-12.49 | $-0.13 | needs ~2746 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13206 | 573 | 563 | 3 | 99.14c | $+11.55 | $+0.21 | needs ~334 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5238 | 5211 | 5176 | 374 | 92.71c | $-193.77 | $-0.40 | needs ~619 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11062 | 751 | 707 | 3 | 99.68c | $-89.75 | $-0.13 | needs ~1526 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8936 | 132 | 126 | 0 | 99.80c | $+22.94 | $+0.18 | needs ~1143 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11062 | 383 | 340 | 4 | 99.25c | $-142.15 | $-0.40 | needs ~714 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13426 | 2827 | 2717 | 26 | 98.91c | $+206.74 | $+0.08 | needs ~493 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8792 | 1006 | 955 | 3 | 99.72c | $-52.80 | $-0.05 | needs ~1610 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13206 | 573 | 546 | 3 | 99.16c | $+145.81 | $+0.26 | needs ~259 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5238 | 5211 | 5133 | 374 | 92.85c | $-2497.13 | $-0.52 | needs ~687 more bets with no loss |

