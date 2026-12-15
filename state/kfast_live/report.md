# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15611 coin-windows from 2026-11-10T10:30 to 2026-12-15T09:00 UTC (2001 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **219 of 15611** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10902 | 747 | 723 | 3 | 99.67c | $-14.16 | $-0.20 | needs ~2309 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8813 | 131 | 128 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2083 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10902 | 380 | 370 | 4 | 99.25c | $-13.20 | $-0.36 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13222 | 2791 | 2759 | 26 | 98.88c | $+18.97 | $+0.07 | needs ~561 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8668 | 995 | 972 | 3 | 99.71c | $-12.51 | $-0.13 | needs ~2723 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13005 | 565 | 555 | 3 | 99.14c | $+11.08 | $+0.20 | needs ~339 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5150 | 5124 | 5090 | 368 | 92.73c | $-203.07 | $-0.43 | needs ~633 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10902 | 747 | 703 | 3 | 99.68c | $-90.48 | $-0.13 | needs ~1526 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8813 | 131 | 125 | 0 | 99.80c | $+22.85 | $+0.18 | needs ~1139 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10902 | 380 | 338 | 4 | 99.25c | $-143.34 | $-0.41 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13222 | 2791 | 2682 | 26 | 98.91c | $+174.57 | $+0.06 | needs ~524 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8668 | 995 | 946 | 3 | 99.72c | $-53.89 | $-0.06 | needs ~1607 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13005 | 565 | 539 | 3 | 99.16c | $+140.59 | $+0.26 | needs ~266 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5150 | 5124 | 5048 | 368 | 92.88c | $-2577.21 | $-0.54 | needs ~700 more bets with no loss |

