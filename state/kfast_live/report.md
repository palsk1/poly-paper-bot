# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17934 coin-windows from 2026-11-10T10:30 to 2026-12-20T09:45 UTC (2260 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **257 of 17934** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12416 | 829 | 804 | 4 | 99.68c | $-22.59 | $-0.28 | needs ~2871 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9982 | 143 | 140 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2242 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12416 | 421 | 411 | 5 | 99.25c | $-20.43 | $-0.50 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15125 | 3113 | 3075 | 31 | 98.89c | $-1.73 | $-0.01 | needs ~827 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9806 | 1104 | 1079 | 3 | 99.71c | $-10.65 | $-0.10 | needs ~2625 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14870 | 624 | 612 | 4 | 99.15c | $+4.75 | $+0.08 | needs ~472 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5915 | 5883 | 5845 | 431 | 92.62c | $-252.09 | $-0.46 | needs ~718 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12416 | 829 | 776 | 4 | 99.68c | $-169.31 | $-0.22 | needs ~1906 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9982 | 143 | 135 | 0 | 99.81c | $+23.94 | $+0.18 | needs ~1168 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12416 | 421 | 375 | 5 | 99.25c | $-216.71 | $-0.56 | needs ~856 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15125 | 3113 | 2988 | 31 | 98.92c | $-29.10 | $-0.01 | needs ~777 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9806 | 1104 | 1044 | 3 | 99.72c | $-27.97 | $-0.03 | needs ~1503 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14870 | 624 | 594 | 4 | 99.17c | $+78.92 | $+0.13 | needs ~384 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5915 | 5883 | 5790 | 431 | 92.75c | $-3137.77 | $-0.58 | needs ~787 more bets with no loss |

