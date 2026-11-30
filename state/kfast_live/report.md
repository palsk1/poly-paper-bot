# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9950 coin-windows from 2026-11-10T10:30 to 2026-11-30T07:00 UTC (1372 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **169 of 9950** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6989 | 559 | 543 | 2 | 99.64c | $-6.33 | $-0.12 | needs ~1560 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5682 | 100 | 98 | 0 | 99.79c | $+1.04 | $+0.11 | needs ~2074 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6989 | 296 | 286 | 3 | 99.21c | $-8.16 | $-0.28 | needs ~591 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8462 | 1952 | 1932 | 24 | 98.85c | $-38.33 | $-0.20 | needs ~1078 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5608 | 739 | 722 | 3 | 99.71c | $-16.65 | $-0.23 | needs ~2880 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8330 | 417 | 409 | 3 | 99.02c | $+5.29 | $+0.13 | needs ~357 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3371 | 3350 | 3330 | 235 | 92.86c | $-115.54 | $-0.37 | needs ~455 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6989 | 559 | 528 | 2 | 99.65c | $-25.58 | $-0.05 | needs ~1076 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5682 | 100 | 95 | 0 | 99.80c | $+17.54 | $+0.18 | needs ~1161 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6989 | 296 | 261 | 3 | 99.20c | $-90.53 | $-0.34 | needs ~570 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8462 | 1952 | 1887 | 24 | 98.88c | $-385.84 | $-0.20 | needs ~1039 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5608 | 739 | 706 | 3 | 99.72c | $-114.12 | $-0.16 | needs ~1823 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8330 | 417 | 399 | 3 | 99.03c | $+75.05 | $+0.19 | needs ~305 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3371 | 3350 | 3303 | 235 | 92.99c | $-1476.63 | $-0.48 | needs ~497 more bets with no loss |

