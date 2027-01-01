# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25265 coin-windows from 2026-11-10T10:30 to 2027-01-01T10:45 UTC (3074 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **370 of 25265** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17254 | 1173 | 1145 | 4 | 99.68c | $-16.04 | $-0.14 | needs ~2653 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13700 | 206 | 203 | 0 | 99.79c | $+2.09 | $+0.10 | needs ~2028 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17254 | 569 | 558 | 5 | 99.26c | $-10.01 | $-0.18 | needs ~734 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21178 | 4160 | 4117 | 40 | 98.90c | $+7.93 | $+0.02 | needs ~833 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13478 | 1575 | 1547 | 4 | 99.71c | $-11.00 | $-0.07 | needs ~2693 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20804 | 897 | 883 | 6 | 99.30c | $-8.47 | $-0.10 | needs ~912 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8339 | 8293 | 8249 | 603 | 92.77c | $-422.00 | $-0.55 | needs ~1048 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17254 | 1173 | 1112 | 4 | 99.69c | $-78.77 | $-0.07 | needs ~1633 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13700 | 206 | 195 | 0 | 99.80c | $+36.45 | $+0.18 | needs ~1044 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17254 | 569 | 511 | 5 | 99.25c | $-114.55 | $-0.22 | needs ~712 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21178 | 4160 | 3994 | 40 | 98.92c | $+89.20 | $+0.02 | needs ~735 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13478 | 1575 | 1508 | 4 | 99.71c | $+4.95 | $+0.00 | needs ~1440 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20804 | 897 | 864 | 6 | 99.31c | $-32.59 | $-0.04 | needs ~727 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8339 | 8293 | 8178 | 603 | 92.89c | $-4917.04 | $-0.64 | needs ~1123 more bets with no loss |

