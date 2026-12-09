# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 13748 coin-windows from 2026-11-10T10:30 to 2026-12-09T05:15 UTC (1794 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **193 of 13748** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9688 | 662 | 642 | 2 | 99.66c | $-5.22 | $-0.08 | needs ~1655 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7861 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9688 | 344 | 334 | 3 | 99.24c | $-5.34 | $-0.16 | needs ~571 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11699 | 2482 | 2456 | 24 | 98.91c | $+1.40 | $+0.01 | needs ~736 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7728 | 891 | 872 | 3 | 99.72c | $-14.71 | $-0.17 | needs ~2923 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11517 | 497 | 488 | 3 | 99.11c | $+7.82 | $+0.16 | needs ~365 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4482 | 4456 | 4428 | 316 | 92.77c | $-151.04 | $-0.37 | needs ~539 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9688 | 662 | 624 | 2 | 99.67c | $-7.02 | $-0.01 | needs ~1083 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7861 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9688 | 344 | 304 | 3 | 99.23c | $-64.24 | $-0.20 | needs ~552 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11699 | 2482 | 2396 | 24 | 98.94c | $+0.27 | $+0.00 | needs ~706 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7728 | 891 | 848 | 3 | 99.72c | $-82.85 | $-0.10 | needs ~1754 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11517 | 497 | 473 | 3 | 99.12c | $+103.71 | $+0.22 | needs ~300 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4482 | 4456 | 4392 | 316 | 92.91c | $-1988.57 | $-0.48 | needs ~600 more bets with no loss |

