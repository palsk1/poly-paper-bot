# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17447 coin-windows from 2026-11-10T10:30 to 2026-12-19T09:15 UTC (2205 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **250 of 17447** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12105 | 798 | 774 | 4 | 99.68c | $-23.57 | $-0.30 | needs ~2975 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9741 | 141 | 138 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12105 | 408 | 398 | 5 | 99.26c | $-21.64 | $-0.54 | needs ~906 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14729 | 3041 | 3007 | 31 | 98.88c | $-5.83 | $-0.02 | needs ~864 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9570 | 1067 | 1042 | 3 | 99.71c | $-11.27 | $-0.11 | needs ~2654 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14483 | 606 | 594 | 4 | 99.13c | $+4.58 | $+0.08 | needs ~462 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5747 | 5715 | 5678 | 421 | 92.60c | $-258.28 | $-0.49 | needs ~722 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12105 | 798 | 747 | 4 | 99.69c | $-181.12 | $-0.24 | needs ~1975 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9741 | 141 | 133 | 0 | 99.81c | $+23.67 | $+0.18 | needs ~1165 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12105 | 408 | 363 | 5 | 99.26c | $-228.56 | $-0.61 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14729 | 3041 | 2920 | 31 | 98.91c | $-70.81 | $-0.02 | needs ~814 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9570 | 1067 | 1008 | 3 | 99.72c | $-36.85 | $-0.04 | needs ~1536 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14483 | 606 | 577 | 4 | 99.15c | $+75.77 | $+0.13 | needs ~379 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5747 | 5715 | 5625 | 421 | 92.74c | $-3196.37 | $-0.61 | needs ~791 more bets with no loss |

