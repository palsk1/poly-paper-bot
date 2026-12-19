# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17357 coin-windows from 2026-11-10T10:30 to 2026-12-19T05:00 UTC (2195 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **249 of 17357** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12048 | 797 | 773 | 4 | 99.68c | $-23.58 | $-0.30 | needs ~2974 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9698 | 141 | 138 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12048 | 406 | 396 | 5 | 99.26c | $-21.74 | $-0.55 | needs ~906 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14651 | 3024 | 2990 | 31 | 98.88c | $-6.93 | $-0.02 | needs ~873 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9528 | 1061 | 1036 | 3 | 99.71c | $-11.29 | $-0.11 | needs ~2643 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14409 | 602 | 590 | 4 | 99.13c | $+4.49 | $+0.08 | needs ~461 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5722 | 5691 | 5654 | 420 | 92.60c | $-266.96 | $-0.51 | needs ~734 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12048 | 797 | 746 | 4 | 99.69c | $-181.30 | $-0.24 | needs ~1975 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9698 | 141 | 133 | 0 | 99.81c | $+23.67 | $+0.18 | needs ~1165 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12048 | 406 | 361 | 5 | 99.26c | $-229.56 | $-0.61 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14651 | 3024 | 2903 | 31 | 98.91c | $-82.26 | $-0.03 | needs ~824 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9528 | 1061 | 1003 | 3 | 99.72c | $-37.56 | $-0.04 | needs ~1534 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14409 | 602 | 573 | 4 | 99.14c | $+74.65 | $+0.13 | needs ~379 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5722 | 5691 | 5601 | 420 | 92.74c | $-3281.53 | $-0.63 | needs ~803 more bets with no loss |

