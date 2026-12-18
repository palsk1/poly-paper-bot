# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16988 coin-windows from 2026-11-10T10:30 to 2026-12-18T07:00 UTC (2154 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **242 of 16988** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11795 | 784 | 760 | 4 | 99.68c | $-23.73 | $-0.31 | needs ~2958 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9498 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11795 | 395 | 385 | 5 | 99.26c | $-22.31 | $-0.58 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14350 | 2985 | 2950 | 30 | 98.88c | $-0.77 | $-0.00 | needs ~800 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9340 | 1048 | 1024 | 3 | 99.71c | $-11.68 | $-0.11 | needs ~2691 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14106 | 594 | 583 | 4 | 99.12c | $+4.18 | $+0.07 | needs ~464 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5606 | 5576 | 5538 | 402 | 92.67c | $-200.41 | $-0.39 | needs ~636 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11795 | 784 | 737 | 4 | 99.69c | $-183.51 | $-0.25 | needs ~1977 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9498 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11795 | 395 | 349 | 5 | 99.25c | $-235.36 | $-0.65 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14350 | 2985 | 2865 | 30 | 98.91c | $-21.51 | $-0.01 | needs ~752 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9340 | 1048 | 989 | 3 | 99.72c | $-42.06 | $-0.04 | needs ~1557 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14106 | 594 | 566 | 4 | 99.14c | $+71.23 | $+0.12 | needs ~382 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5606 | 5576 | 5490 | 402 | 92.81c | $-2602.89 | $-0.51 | needs ~705 more bets with no loss |

