# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15773 coin-windows from 2026-11-10T10:30 to 2026-12-15T13:30 UTC (2019 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **225 of 15773** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11008 | 748 | 724 | 3 | 99.67c | $-14.16 | $-0.20 | needs ~2313 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8892 | 131 | 128 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2083 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11008 | 381 | 371 | 4 | 99.25c | $-13.15 | $-0.35 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13351 | 2809 | 2777 | 26 | 98.88c | $+21.02 | $+0.08 | needs ~541 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8746 | 1002 | 979 | 3 | 99.71c | $-12.48 | $-0.13 | needs ~2737 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13134 | 571 | 561 | 3 | 99.14c | $+11.54 | $+0.21 | needs ~333 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5203 | 5176 | 5141 | 374 | 92.69c | $-205.52 | $-0.43 | needs ~634 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11008 | 748 | 704 | 3 | 99.68c | $-90.39 | $-0.13 | needs ~1527 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8892 | 131 | 125 | 0 | 99.80c | $+22.85 | $+0.18 | needs ~1139 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11008 | 381 | 339 | 4 | 99.25c | $-142.84 | $-0.41 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13351 | 2809 | 2699 | 26 | 98.91c | $+194.91 | $+0.07 | needs ~503 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8746 | 1002 | 952 | 3 | 99.72c | $-53.06 | $-0.06 | needs ~1608 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13134 | 571 | 544 | 3 | 99.15c | $+145.62 | $+0.26 | needs ~259 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5203 | 5176 | 5098 | 374 | 92.83c | $-2613.91 | $-0.55 | needs ~702 more bets with no loss |

