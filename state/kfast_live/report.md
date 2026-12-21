# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18122 coin-windows from 2026-11-10T10:30 to 2026-12-21T02:15 UTC (2280 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **254 of 18122** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12545 | 843 | 818 | 4 | 99.69c | $-23.06 | $-0.28 | needs ~3025 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10082 | 142 | 139 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2226 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12545 | 425 | 415 | 5 | 99.27c | $-20.75 | $-0.50 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15294 | 3155 | 3117 | 31 | 98.89c | $+1.74 | $+0.01 | needs ~795 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9906 | 1109 | 1084 | 3 | 99.71c | $-10.51 | $-0.10 | needs ~2611 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15032 | 632 | 620 | 4 | 99.16c | $+4.70 | $+0.08 | needs ~480 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5979 | 5947 | 5908 | 436 | 92.65c | $-272.71 | $-0.50 | needs ~752 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12545 | 843 | 791 | 4 | 99.69c | $-172.56 | $-0.22 | needs ~1980 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10082 | 142 | 134 | 0 | 99.81c | $+23.85 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12545 | 425 | 380 | 5 | 99.27c | $-219.48 | $-0.56 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15294 | 3155 | 3029 | 31 | 98.92c | $+6.72 | $+0.00 | needs ~744 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9906 | 1109 | 1048 | 3 | 99.72c | $-26.51 | $-0.02 | needs ~1494 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15032 | 632 | 602 | 4 | 99.18c | $+79.17 | $+0.13 | needs ~389 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5979 | 5947 | 5854 | 436 | 92.78c | $-3345.26 | $-0.61 | needs ~821 more bets with no loss |

