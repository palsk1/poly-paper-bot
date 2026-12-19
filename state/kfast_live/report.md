# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17537 coin-windows from 2026-11-10T10:30 to 2026-12-19T13:30 UTC (2215 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **250 of 17537** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12162 | 801 | 777 | 4 | 99.68c | $-23.55 | $-0.30 | needs ~2982 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9786 | 141 | 138 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12162 | 409 | 399 | 5 | 99.26c | $-21.59 | $-0.54 | needs ~906 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14803 | 3051 | 3016 | 31 | 98.88c | $-5.59 | $-0.02 | needs ~862 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9613 | 1073 | 1048 | 3 | 99.71c | $-11.23 | $-0.11 | needs ~2661 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14556 | 607 | 595 | 4 | 99.13c | $+4.58 | $+0.08 | needs ~463 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5772 | 5740 | 5703 | 422 | 92.61c | $-253.33 | $-0.48 | needs ~716 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12162 | 801 | 750 | 4 | 99.69c | $-180.67 | $-0.24 | needs ~1977 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9786 | 141 | 133 | 0 | 99.81c | $+23.67 | $+0.18 | needs ~1165 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12162 | 409 | 364 | 5 | 99.26c | $-228.06 | $-0.61 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14803 | 3051 | 2929 | 31 | 98.91c | $-68.24 | $-0.02 | needs ~813 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9613 | 1073 | 1013 | 3 | 99.72c | $-36.06 | $-0.04 | needs ~1536 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14556 | 607 | 578 | 4 | 99.15c | $+75.86 | $+0.13 | needs ~380 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5772 | 5740 | 5649 | 422 | 92.74c | $-3147.06 | $-0.60 | needs ~784 more bets with no loss |

