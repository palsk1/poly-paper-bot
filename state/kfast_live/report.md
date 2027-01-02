# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25832 coin-windows from 2026-11-10T10:30 to 2027-01-02T07:15 UTC (3137 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **376 of 25832** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17657 | 1189 | 1160 | 4 | 99.68c | $-15.86 | $-0.14 | needs ~2659 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14029 | 210 | 207 | 0 | 99.80c | $+2.10 | $+0.10 | needs ~2058 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17657 | 582 | 571 | 5 | 99.26c | $-9.28 | $-0.16 | needs ~727 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21672 | 4220 | 4176 | 40 | 98.90c | $+12.47 | $+0.03 | needs ~790 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13795 | 1602 | 1574 | 4 | 99.71c | $-10.87 | $-0.07 | needs ~2721 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21296 | 910 | 896 | 6 | 99.31c | $-8.29 | $-0.09 | needs ~919 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8481 | 8435 | 8390 | 613 | 92.76c | $-420.02 | $-0.54 | needs ~1047 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17657 | 1189 | 1127 | 4 | 99.69c | $-75.74 | $-0.07 | needs ~1628 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14029 | 210 | 199 | 0 | 99.80c | $+36.90 | $+0.18 | needs ~1050 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17657 | 582 | 524 | 5 | 99.26c | $-107.16 | $-0.20 | needs ~705 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21672 | 4220 | 4052 | 40 | 98.93c | $+135.92 | $+0.03 | needs ~689 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13795 | 1602 | 1534 | 4 | 99.71c | $+8.56 | $+0.01 | needs ~1439 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21296 | 910 | 877 | 6 | 99.32c | $-29.84 | $-0.03 | needs ~730 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8481 | 8435 | 8319 | 613 | 92.88c | $-4903.52 | $-0.63 | needs ~1123 more bets with no loss |

