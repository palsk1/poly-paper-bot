# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25472 coin-windows from 2026-11-10T10:30 to 2027-01-01T19:00 UTC (3097 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **373 of 25472** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17402 | 1181 | 1153 | 4 | 99.68c | $-15.88 | $-0.14 | needs ~2646 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13821 | 209 | 206 | 0 | 99.80c | $+2.09 | $+0.10 | needs ~2058 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17402 | 572 | 561 | 5 | 99.26c | $-9.78 | $-0.17 | needs ~730 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21361 | 4178 | 4135 | 40 | 98.90c | $+11.00 | $+0.03 | needs ~799 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13590 | 1582 | 1554 | 4 | 99.71c | $-10.97 | $-0.07 | needs ~2701 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20985 | 903 | 889 | 6 | 99.30c | $-8.41 | $-0.09 | needs ~916 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8386 | 8340 | 8296 | 609 | 92.76c | $-443.12 | $-0.57 | needs ~1080 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17402 | 1181 | 1120 | 4 | 99.69c | $-76.55 | $-0.07 | needs ~1625 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13821 | 209 | 198 | 0 | 99.80c | $+36.72 | $+0.18 | needs ~1051 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17402 | 572 | 514 | 5 | 99.25c | $-112.16 | $-0.21 | needs ~708 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21361 | 4178 | 4012 | 40 | 98.92c | $+120.48 | $+0.03 | needs ~701 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13590 | 1582 | 1515 | 4 | 99.71c | $+5.85 | $+0.00 | needs ~1440 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20985 | 903 | 870 | 6 | 99.32c | $-31.55 | $-0.04 | needs ~729 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8386 | 8340 | 8225 | 609 | 92.88c | $-5130.19 | $-0.67 | needs ~1156 more bets with no loss |

