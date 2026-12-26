# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21560 coin-windows from 2026-11-10T10:30 to 2026-12-26T15:00 UTC (2662 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **311 of 21560** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14799 | 1004 | 976 | 4 | 99.70c | $-20.75 | $-0.21 | needs ~3056 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11821 | 173 | 170 | 0 | 99.81c | $+1.46 | $+0.09 | needs ~2505 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14799 | 482 | 471 | 5 | 99.27c | $-16.98 | $-0.36 | needs ~852 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18125 | 3662 | 3619 | 36 | 98.90c | $-3.23 | $-0.01 | needs ~909 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11633 | 1343 | 1316 | 4 | 99.69c | $-13.73 | $-0.10 | needs ~2665 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17796 | 761 | 748 | 5 | 99.26c | $-3.38 | $-0.05 | needs ~731 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7155 | 7117 | 7075 | 514 | 92.71c | $-292.19 | $-0.44 | needs ~818 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14799 | 1004 | 946 | 4 | 99.70c | $-137.60 | $-0.14 | needs ~1922 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11821 | 173 | 164 | 0 | 99.82c | $+27.47 | $+0.17 | needs ~1219 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14799 | 482 | 431 | 5 | 99.27c | $-183.09 | $-0.41 | needs ~831 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18125 | 3662 | 3516 | 36 | 98.93c | $-32.04 | $-0.01 | needs ~835 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11633 | 1343 | 1279 | 4 | 99.70c | $-40.46 | $-0.03 | needs ~1542 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17796 | 761 | 730 | 5 | 99.28c | $+8.40 | $+0.01 | needs ~589 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7155 | 7117 | 7016 | 514 | 92.84c | $-3560.96 | $-0.54 | needs ~889 more bets with no loss |

