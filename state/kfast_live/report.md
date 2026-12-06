# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12173 coin-windows from 2026-11-10T10:30 to 2026-12-06T03:45 UTC (1619 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **178 of 12173** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8603 | 623 | 604 | 2 | 99.65c | $-5.63 | $-0.09 | needs ~1620 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6989 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8603 | 325 | 315 | 3 | 99.23c | $-6.38 | $-0.20 | needs ~577 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10385 | 2270 | 2244 | 24 | 98.89c | $-15.58 | $-0.07 | needs ~893 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6879 | 840 | 822 | 3 | 99.71c | $-15.00 | $-0.18 | needs ~2825 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10214 | 465 | 456 | 3 | 99.05c | $+7.61 | $+0.17 | needs ~345 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3995 | 3972 | 3946 | 280 | 92.85c | $-148.73 | $-0.40 | needs ~525 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8603 | 623 | 587 | 2 | 99.66c | $-13.90 | $-0.02 | needs ~1079 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6989 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8603 | 325 | 288 | 3 | 99.22c | $-73.47 | $-0.25 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10385 | 2270 | 2191 | 24 | 98.93c | $-167.29 | $-0.08 | needs ~864 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6879 | 840 | 800 | 3 | 99.72c | $-89.59 | $-0.11 | needs ~1734 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10214 | 465 | 442 | 3 | 99.07c | $+99.20 | $+0.22 | needs ~288 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3995 | 3972 | 3914 | 280 | 92.99c | $-1894.68 | $-0.52 | needs ~577 more bets with no loss |

