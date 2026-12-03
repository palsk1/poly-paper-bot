# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10814 coin-windows from 2026-11-10T10:30 to 2026-12-03T14:30 UTC (1468 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **176 of 10814** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7583 | 590 | 573 | 2 | 99.64c | $-5.72 | $-0.10 | needs ~1551 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6176 | 104 | 102 | 0 | 99.79c | $+1.06 | $+0.10 | needs ~2116 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7583 | 304 | 294 | 3 | 99.21c | $-7.43 | $-0.25 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9197 | 2085 | 2064 | 24 | 98.85c | $-24.60 | $-0.12 | needs ~946 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6080 | 773 | 756 | 3 | 99.70c | $-15.34 | $-0.20 | needs ~2677 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9041 | 441 | 433 | 3 | 99.01c | $+7.53 | $+0.18 | needs ~330 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3650 | 3628 | 3607 | 258 | 92.88c | $-166.31 | $-0.49 | needs ~545 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7583 | 590 | 557 | 2 | 99.65c | $-17.45 | $-0.03 | needs ~1057 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6176 | 104 | 99 | 0 | 99.80c | $+18.08 | $+0.18 | needs ~1170 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7583 | 304 | 268 | 3 | 99.20c | $-83.69 | $-0.30 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9197 | 2085 | 2015 | 24 | 98.88c | $-257.05 | $-0.13 | needs ~918 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6080 | 773 | 739 | 3 | 99.71c | $-98.31 | $-0.13 | needs ~1700 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9041 | 441 | 422 | 3 | 99.03c | $+96.47 | $+0.23 | needs ~281 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3650 | 3628 | 3577 | 258 | 93.02c | $-2025.12 | $-0.60 | needs ~593 more bets with no loss |

