# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21875 coin-windows from 2026-11-10T10:30 to 2026-12-27T02:15 UTC (2697 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **319 of 21875** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15016 | 1037 | 1009 | 4 | 99.69c | $-19.70 | $-0.20 | needs ~2943 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11982 | 180 | 177 | 0 | 99.81c | $+1.48 | $+0.08 | needs ~2570 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15016 | 499 | 488 | 5 | 99.27c | $-15.46 | $-0.32 | needs ~821 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18392 | 3723 | 3680 | 36 | 98.91c | $+2.26 | $+0.01 | needs ~855 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11794 | 1389 | 1361 | 4 | 99.70c | $-13.06 | $-0.10 | needs ~2653 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18056 | 782 | 769 | 5 | 99.27c | $-3.03 | $-0.04 | needs ~740 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7268 | 7229 | 7187 | 521 | 92.74c | $-305.68 | $-0.46 | needs ~844 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15016 | 1037 | 979 | 4 | 99.70c | $-124.74 | $-0.13 | needs ~1848 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11982 | 180 | 171 | 0 | 99.82c | $+28.28 | $+0.16 | needs ~1229 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15016 | 499 | 446 | 5 | 99.26c | $-168.50 | $-0.36 | needs ~801 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18392 | 3723 | 3576 | 36 | 98.93c | $+24.44 | $+0.01 | needs ~779 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11794 | 1389 | 1324 | 4 | 99.70c | $-30.14 | $-0.02 | needs ~1512 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18056 | 782 | 751 | 5 | 99.29c | $+13.45 | $+0.02 | needs ~593 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7268 | 7229 | 7126 | 521 | 92.87c | $-3698.31 | $-0.55 | needs ~915 more bets with no loss |

