# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11561 coin-windows from 2026-11-10T10:30 to 2026-12-05T05:00 UTC (1551 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11561** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8135 | 609 | 590 | 2 | 99.65c | $-5.69 | $-0.10 | needs ~1591 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6605 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8135 | 313 | 303 | 3 | 99.21c | $-6.98 | $-0.23 | needs ~577 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9846 | 2184 | 2162 | 24 | 98.87c | $-19.11 | $-0.09 | needs ~912 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6508 | 807 | 789 | 3 | 99.71c | $-15.19 | $-0.19 | needs ~2757 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9685 | 456 | 447 | 3 | 99.04c | $+7.57 | $+0.17 | needs ~339 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3848 | 3825 | 3801 | 270 | 92.87c | $-153.08 | $-0.43 | needs ~529 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8135 | 609 | 574 | 2 | 99.66c | $-15.56 | $-0.03 | needs ~1070 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6605 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8135 | 313 | 277 | 3 | 99.21c | $-79.19 | $-0.28 | needs ~558 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9846 | 2184 | 2111 | 24 | 98.90c | $-202.82 | $-0.10 | needs ~884 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6508 | 807 | 770 | 3 | 99.71c | $-94.06 | $-0.12 | needs ~1720 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9685 | 456 | 434 | 3 | 99.06c | $+98.09 | $+0.22 | needs ~285 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3848 | 3825 | 3771 | 270 | 93.01c | $-1919.06 | $-0.54 | needs ~580 more bets with no loss |

