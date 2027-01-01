# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25517 coin-windows from 2026-11-10T10:30 to 2027-01-01T20:15 UTC (3102 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **374 of 25517** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17438 | 1181 | 1153 | 4 | 99.68c | $-15.88 | $-0.14 | needs ~2646 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13848 | 209 | 206 | 0 | 99.80c | $+2.09 | $+0.10 | needs ~2058 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17438 | 572 | 561 | 5 | 99.26c | $-9.78 | $-0.17 | needs ~730 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21403 | 4181 | 4138 | 40 | 98.90c | $+11.12 | $+0.03 | needs ~798 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13616 | 1584 | 1556 | 4 | 99.71c | $-10.97 | $-0.07 | needs ~2705 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21027 | 904 | 890 | 6 | 99.30c | $-8.39 | $-0.09 | needs ~916 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8393 | 8347 | 8303 | 610 | 92.76c | $-448.76 | $-0.58 | needs ~1089 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17438 | 1181 | 1120 | 4 | 99.69c | $-76.55 | $-0.07 | needs ~1625 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13848 | 209 | 198 | 0 | 99.80c | $+36.72 | $+0.18 | needs ~1051 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17438 | 572 | 514 | 5 | 99.25c | $-112.16 | $-0.21 | needs ~708 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21403 | 4181 | 4015 | 40 | 98.92c | $+121.80 | $+0.03 | needs ~700 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13616 | 1584 | 1517 | 4 | 99.71c | $+6.03 | $+0.00 | needs ~1441 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21027 | 904 | 871 | 6 | 99.32c | $-31.31 | $-0.04 | needs ~729 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8393 | 8347 | 8232 | 610 | 92.88c | $-5186.31 | $-0.67 | needs ~1164 more bets with no loss |

