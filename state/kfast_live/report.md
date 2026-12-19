# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17258 coin-windows from 2026-11-10T10:30 to 2026-12-19T00:45 UTC (2184 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **247 of 17258** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11993 | 789 | 765 | 4 | 99.68c | $-23.76 | $-0.31 | needs ~2985 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9662 | 140 | 137 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2211 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11993 | 400 | 390 | 5 | 99.26c | $-22.06 | $-0.56 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14579 | 3002 | 2968 | 30 | 98.88c | $+0.90 | $+0.00 | needs ~784 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9495 | 1059 | 1035 | 3 | 99.71c | $-11.39 | $-0.11 | needs ~2662 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14337 | 599 | 587 | 4 | 99.12c | $+4.49 | $+0.08 | needs ~459 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5672 | 5642 | 5605 | 411 | 92.63c | $-225.34 | $-0.43 | needs ~673 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11993 | 789 | 739 | 4 | 99.69c | $-183.48 | $-0.24 | needs ~1983 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9662 | 140 | 132 | 0 | 99.81c | $+23.58 | $+0.18 | needs ~1162 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11993 | 400 | 355 | 5 | 99.26c | $-232.78 | $-0.63 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14579 | 3002 | 2881 | 30 | 98.91c | $-4.08 | $-0.00 | needs ~736 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9495 | 1059 | 1002 | 3 | 99.72c | $-38.50 | $-0.04 | needs ~1542 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14337 | 599 | 570 | 4 | 99.14c | $+74.37 | $+0.13 | needs ~378 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5672 | 5642 | 5553 | 411 | 92.77c | $-2858.25 | $-0.55 | needs ~741 more bets with no loss |

