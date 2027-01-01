# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25562 coin-windows from 2026-11-10T10:30 to 2027-01-01T21:30 UTC (3107 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **374 of 25562** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17473 | 1181 | 1153 | 4 | 99.68c | $-15.88 | $-0.14 | needs ~2646 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13878 | 209 | 206 | 0 | 99.80c | $+2.09 | $+0.10 | needs ~2058 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17473 | 574 | 563 | 5 | 99.26c | $-9.68 | $-0.17 | needs ~729 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21442 | 4186 | 4143 | 40 | 98.90c | $+11.23 | $+0.03 | needs ~798 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13645 | 1584 | 1556 | 4 | 99.71c | $-10.97 | $-0.07 | needs ~2705 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21067 | 906 | 892 | 6 | 99.30c | $-8.39 | $-0.09 | needs ~918 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8402 | 8356 | 8312 | 610 | 92.77c | $-445.56 | $-0.57 | needs ~1084 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17473 | 1181 | 1120 | 4 | 99.69c | $-76.55 | $-0.07 | needs ~1625 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13878 | 209 | 198 | 0 | 99.80c | $+36.72 | $+0.18 | needs ~1051 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17473 | 574 | 516 | 5 | 99.25c | $-111.16 | $-0.21 | needs ~707 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21442 | 4186 | 4020 | 40 | 98.92c | $+122.97 | $+0.03 | needs ~700 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13645 | 1584 | 1517 | 4 | 99.71c | $+6.03 | $+0.00 | needs ~1441 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21067 | 906 | 873 | 6 | 99.32c | $-31.13 | $-0.04 | needs ~730 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8402 | 8356 | 8241 | 610 | 92.88c | $-5154.38 | $-0.67 | needs ~1160 more bets with no loss |

