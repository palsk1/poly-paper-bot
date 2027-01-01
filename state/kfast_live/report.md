# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25202 coin-windows from 2026-11-10T10:30 to 2027-01-01T07:45 UTC (3067 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **369 of 25202** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17215 | 1172 | 1144 | 4 | 99.68c | $-16.04 | $-0.14 | needs ~2651 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13669 | 206 | 203 | 0 | 99.79c | $+2.09 | $+0.10 | needs ~2028 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17215 | 569 | 558 | 5 | 99.26c | $-10.01 | $-0.18 | needs ~734 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21126 | 4154 | 4111 | 40 | 98.90c | $+7.27 | $+0.02 | needs ~840 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13446 | 1572 | 1544 | 4 | 99.71c | $-11.00 | $-0.07 | needs ~2688 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20752 | 895 | 881 | 6 | 99.31c | $-9.10 | $-0.10 | needs ~932 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8322 | 8276 | 8232 | 603 | 92.77c | $-429.72 | $-0.56 | needs ~1059 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17215 | 1172 | 1111 | 4 | 99.69c | $-78.86 | $-0.07 | needs ~1632 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13669 | 206 | 195 | 0 | 99.80c | $+36.45 | $+0.18 | needs ~1044 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17215 | 569 | 511 | 5 | 99.25c | $-114.55 | $-0.22 | needs ~712 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21126 | 4154 | 3988 | 40 | 98.92c | $+82.38 | $+0.02 | needs ~742 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13446 | 1572 | 1505 | 4 | 99.71c | $+4.68 | $+0.00 | needs ~1439 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20752 | 895 | 862 | 6 | 99.32c | $-38.96 | $-0.04 | needs ~743 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8322 | 8276 | 8161 | 603 | 92.88c | $-4992.00 | $-0.65 | needs ~1134 more bets with no loss |

