# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14342 coin-windows from 2026-11-10T10:30 to 2026-12-10T22:45 UTC (1860 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **200 of 14342** windows. Reading the Kalshi book takes about 146 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10057 | 681 | 661 | 2 | 99.67c | $-5.08 | $-0.08 | needs ~1682 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8134 | 109 | 107 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2220 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10057 | 348 | 338 | 3 | 99.24c | $-5.14 | $-0.15 | needs ~571 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12185 | 2574 | 2546 | 24 | 98.91c | $+9.42 | $+0.04 | needs ~655 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7996 | 909 | 887 | 3 | 99.72c | $-14.41 | $-0.16 | needs ~2897 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11988 | 509 | 499 | 3 | 99.12c | $+7.85 | $+0.16 | needs ~373 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4693 | 4667 | 4637 | 331 | 92.78c | $-163.29 | $-0.38 | needs ~565 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10057 | 681 | 643 | 2 | 99.67c | $-4.11 | $-0.01 | needs ~1090 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8134 | 109 | 104 | 0 | 99.81c | $+18.53 | $+0.18 | needs ~1196 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10057 | 348 | 308 | 3 | 99.23c | $-62.20 | $-0.20 | needs ~551 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12185 | 2574 | 2482 | 24 | 98.95c | $+80.35 | $+0.03 | needs ~622 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7996 | 909 | 863 | 3 | 99.72c | $-78.40 | $-0.09 | needs ~1728 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11988 | 509 | 484 | 3 | 99.14c | $+104.93 | $+0.21 | needs ~304 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4693 | 4667 | 4600 | 331 | 92.93c | $-2139.21 | $-0.50 | needs ~628 more bets with no loss |

