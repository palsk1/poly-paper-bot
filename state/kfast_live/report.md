# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24170 coin-windows from 2026-11-10T10:30 to 2026-12-30T17:00 UTC (2952 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **355 of 24170** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16492 | 1134 | 1106 | 4 | 99.69c | $-17.38 | $-0.16 | needs ~2780 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13113 | 200 | 197 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2686 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16492 | 544 | 533 | 5 | 99.26c | $-12.08 | $-0.23 | needs ~769 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20248 | 4031 | 3988 | 40 | 98.91c | $-8.45 | $-0.02 | needs ~1008 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12908 | 1527 | 1499 | 4 | 99.70c | $-11.41 | $-0.08 | needs ~2668 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19881 | 862 | 848 | 6 | 99.30c | $-10.11 | $-0.12 | needs ~932 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8032 | 7987 | 7943 | 587 | 92.77c | $-468.76 | $-0.63 | needs ~1111 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16492 | 1134 | 1073 | 4 | 99.69c | $-94.80 | $-0.09 | needs ~1717 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13113 | 200 | 189 | 0 | 99.82c | $+30.78 | $+0.16 | needs ~1236 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16492 | 544 | 486 | 5 | 99.26c | $-135.42 | $-0.27 | needs ~746 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20248 | 4031 | 3872 | 40 | 98.93c | $-77.79 | $-0.02 | needs ~915 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12908 | 1527 | 1460 | 4 | 99.71c | $-2.98 | $-0.00 | needs ~1452 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19881 | 862 | 829 | 6 | 99.31c | $-51.61 | $-0.06 | needs ~751 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8032 | 7987 | 7873 | 587 | 92.89c | $-5368.28 | $-0.73 | needs ~1184 more bets with no loss |

