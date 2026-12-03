# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10976 coin-windows from 2026-11-10T10:30 to 2026-12-03T19:00 UTC (1486 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 10976** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7695 | 595 | 578 | 2 | 99.64c | $-5.71 | $-0.10 | needs ~1563 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6258 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7695 | 307 | 297 | 3 | 99.21c | $-7.28 | $-0.24 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9334 | 2112 | 2090 | 24 | 98.85c | $-22.87 | $-0.11 | needs ~933 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6164 | 784 | 766 | 3 | 99.70c | $-15.27 | $-0.20 | needs ~2695 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9174 | 447 | 438 | 3 | 99.02c | $+7.52 | $+0.17 | needs ~333 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3703 | 3681 | 3660 | 260 | 92.90c | $-157.89 | $-0.46 | needs ~535 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7695 | 595 | 562 | 2 | 99.65c | $-16.91 | $-0.03 | needs ~1061 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6258 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7695 | 307 | 271 | 3 | 99.20c | $-82.19 | $-0.29 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9334 | 2112 | 2041 | 24 | 98.88c | $-239.39 | $-0.12 | needs ~904 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6164 | 784 | 749 | 3 | 99.71c | $-96.69 | $-0.13 | needs ~1702 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9174 | 447 | 427 | 3 | 99.04c | $+96.91 | $+0.23 | needs ~282 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3703 | 3681 | 3630 | 260 | 93.03c | $-1943.66 | $-0.57 | needs ~583 more bets with no loss |

