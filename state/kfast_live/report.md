# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24053 coin-windows from 2026-11-10T10:30 to 2026-12-30T13:45 UTC (2939 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **353 of 24053** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16421 | 1134 | 1106 | 4 | 99.69c | $-17.38 | $-0.16 | needs ~2780 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13062 | 200 | 197 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2686 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16421 | 543 | 532 | 5 | 99.26c | $-12.13 | $-0.23 | needs ~769 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20155 | 4018 | 3975 | 40 | 98.91c | $-8.89 | $-0.02 | needs ~1011 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12858 | 1523 | 1495 | 4 | 99.70c | $-11.44 | $-0.08 | needs ~2665 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19788 | 861 | 847 | 6 | 99.29c | $-10.12 | $-0.12 | needs ~932 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7997 | 7952 | 7908 | 583 | 92.77c | $-453.34 | $-0.61 | needs ~1086 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16421 | 1134 | 1073 | 4 | 99.69c | $-94.80 | $-0.09 | needs ~1717 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13062 | 200 | 189 | 0 | 99.82c | $+30.78 | $+0.16 | needs ~1236 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16421 | 543 | 485 | 5 | 99.26c | $-135.92 | $-0.27 | needs ~747 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20155 | 4018 | 3860 | 40 | 98.93c | $-82.24 | $-0.02 | needs ~918 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12858 | 1523 | 1456 | 4 | 99.71c | $-3.61 | $-0.00 | needs ~1452 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19788 | 861 | 828 | 6 | 99.31c | $-51.79 | $-0.06 | needs ~750 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7997 | 7952 | 7840 | 583 | 92.89c | $-5209.93 | $-0.71 | needs ~1161 more bets with no loss |

