# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17033 coin-windows from 2026-11-10T10:30 to 2026-12-18T08:15 UTC (2159 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **242 of 17033** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11821 | 787 | 763 | 4 | 99.68c | $-23.64 | $-0.31 | needs ~2949 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9519 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11821 | 397 | 387 | 5 | 99.26c | $-22.20 | $-0.57 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14384 | 2994 | 2959 | 30 | 98.88c | $-0.50 | $-0.00 | needs ~799 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9359 | 1051 | 1027 | 3 | 99.71c | $-11.67 | $-0.11 | needs ~2697 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14139 | 594 | 583 | 4 | 99.12c | $+4.18 | $+0.07 | needs ~464 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5624 | 5594 | 5556 | 403 | 92.66c | $-193.72 | $-0.37 | needs ~626 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11821 | 787 | 740 | 4 | 99.69c | $-182.41 | $-0.24 | needs ~1971 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9519 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11821 | 397 | 351 | 5 | 99.25c | $-234.31 | $-0.64 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14384 | 2994 | 2874 | 30 | 98.91c | $-18.44 | $-0.01 | needs ~751 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9359 | 1051 | 991 | 3 | 99.72c | $-41.78 | $-0.04 | needs ~1557 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14139 | 594 | 566 | 4 | 99.14c | $+71.23 | $+0.12 | needs ~382 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5624 | 5594 | 5508 | 403 | 92.80c | $-2538.57 | $-0.49 | needs ~695 more bets with no loss |

