# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21893 coin-windows from 2026-11-10T10:30 to 2026-12-27T02:45 UTC (2699 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **320 of 21893** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15026 | 1040 | 1012 | 4 | 99.69c | $-19.69 | $-0.19 | needs ~2949 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11989 | 182 | 179 | 0 | 99.81c | $+1.49 | $+0.08 | needs ~2581 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15026 | 500 | 489 | 5 | 99.27c | $-15.41 | $-0.31 | needs ~821 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18406 | 3729 | 3686 | 36 | 98.91c | $+2.40 | $+0.01 | needs ~855 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11799 | 1393 | 1365 | 4 | 99.70c | $-12.98 | $-0.10 | needs ~2649 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18070 | 784 | 771 | 5 | 99.27c | $-3.03 | $-0.04 | needs ~742 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7278 | 7239 | 7197 | 521 | 92.75c | $-303.19 | $-0.45 | needs ~841 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15026 | 1040 | 982 | 4 | 99.70c | $-124.38 | $-0.13 | needs ~1850 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11989 | 182 | 173 | 0 | 99.82c | $+28.55 | $+0.16 | needs ~1230 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15026 | 500 | 447 | 5 | 99.27c | $-168.00 | $-0.36 | needs ~801 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18406 | 3729 | 3581 | 36 | 98.94c | $+26.03 | $+0.01 | needs ~778 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11799 | 1393 | 1328 | 4 | 99.70c | $-29.09 | $-0.02 | needs ~1509 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18070 | 784 | 753 | 5 | 99.29c | $+13.63 | $+0.02 | needs ~594 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7278 | 7239 | 7136 | 521 | 92.87c | $-3673.17 | $-0.55 | needs ~912 more bets with no loss |

