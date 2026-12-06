# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12038 coin-windows from 2026-11-10T10:30 to 2026-12-06T00:00 UTC (1604 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **178 of 12038** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8505 | 622 | 603 | 2 | 99.65c | $-5.64 | $-0.09 | needs ~1618 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6916 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8505 | 325 | 315 | 3 | 99.23c | $-6.38 | $-0.20 | needs ~577 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10271 | 2252 | 2227 | 24 | 98.89c | $-16.70 | $-0.08 | needs ~903 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6806 | 835 | 817 | 3 | 99.71c | $-15.04 | $-0.18 | needs ~2818 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10101 | 463 | 454 | 3 | 99.05c | $+7.58 | $+0.17 | needs ~344 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3960 | 3937 | 3912 | 279 | 92.86c | $-166.42 | $-0.46 | needs ~552 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8505 | 622 | 586 | 2 | 99.66c | $-14.02 | $-0.02 | needs ~1078 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6916 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8505 | 325 | 288 | 3 | 99.22c | $-73.47 | $-0.25 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10271 | 2252 | 2175 | 24 | 98.92c | $-178.51 | $-0.08 | needs ~874 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6806 | 835 | 796 | 3 | 99.72c | $-90.39 | $-0.11 | needs ~1733 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10101 | 463 | 440 | 3 | 99.07c | $+98.75 | $+0.22 | needs ~287 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3960 | 3937 | 3880 | 279 | 93.00c | $-2068.91 | $-0.57 | needs ~605 more bets with no loss |

