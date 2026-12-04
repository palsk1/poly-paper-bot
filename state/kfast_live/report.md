# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11021 coin-windows from 2026-11-10T10:30 to 2026-12-04T09:30 UTC (1491 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11021** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7727 | 597 | 580 | 2 | 99.65c | $-5.71 | $-0.10 | needs ~1568 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6284 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7727 | 307 | 297 | 3 | 99.21c | $-7.28 | $-0.24 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9372 | 2118 | 2096 | 24 | 98.85c | $-22.40 | $-0.11 | needs ~929 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6190 | 786 | 768 | 3 | 99.70c | $-15.24 | $-0.20 | needs ~2695 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9214 | 449 | 440 | 3 | 99.03c | $+7.54 | $+0.17 | needs ~334 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3718 | 3696 | 3675 | 261 | 92.90c | $-157.59 | $-0.46 | needs ~535 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7727 | 597 | 564 | 2 | 99.65c | $-16.73 | $-0.03 | needs ~1064 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6284 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7727 | 307 | 271 | 3 | 99.20c | $-82.19 | $-0.29 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9372 | 2118 | 2047 | 24 | 98.89c | $-234.94 | $-0.11 | needs ~901 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6190 | 786 | 751 | 3 | 99.71c | $-96.26 | $-0.13 | needs ~1701 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9214 | 449 | 428 | 3 | 99.04c | $+97.22 | $+0.23 | needs ~282 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3718 | 3696 | 3645 | 261 | 93.03c | $-1943.54 | $-0.57 | needs ~584 more bets with no loss |

