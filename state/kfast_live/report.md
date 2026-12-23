# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19571 coin-windows from 2026-11-10T10:30 to 2026-12-23T10:15 UTC (2441 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **276 of 19571** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13518 | 900 | 874 | 4 | 99.69c | $-22.20 | $-0.25 | needs ~3033 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10825 | 150 | 147 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2336 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13518 | 449 | 439 | 5 | 99.28c | $-19.28 | $-0.44 | needs ~887 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16507 | 3356 | 3316 | 34 | 98.90c | $-11.21 | $-0.03 | needs ~965 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10643 | 1189 | 1163 | 3 | 99.71c | $-9.11 | $-0.08 | needs ~2535 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16212 | 673 | 660 | 5 | 99.20c | $-4.89 | $-0.07 | needs ~688 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6430 | 6395 | 6355 | 475 | 92.64c | $-352.97 | $-0.60 | needs ~883 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13518 | 900 | 845 | 4 | 99.70c | $-159.88 | $-0.19 | needs ~1959 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10825 | 150 | 142 | 0 | 99.81c | $+24.66 | $+0.17 | needs ~1188 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13518 | 449 | 402 | 5 | 99.27c | $-205.20 | $-0.49 | needs ~866 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16507 | 3356 | 3221 | 34 | 98.93c | $-119.53 | $-0.04 | needs ~904 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10643 | 1189 | 1127 | 3 | 99.72c | $-6.36 | $-0.01 | needs ~1415 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16212 | 673 | 642 | 5 | 99.21c | $-13.41 | $-0.02 | needs ~570 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6430 | 6395 | 6297 | 475 | 92.77c | $-4156.26 | $-0.70 | needs ~953 more bets with no loss |

