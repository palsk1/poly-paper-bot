# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21452 coin-windows from 2026-11-10T10:30 to 2026-12-26T12:00 UTC (2650 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **306 of 21452** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14744 | 998 | 970 | 4 | 99.70c | $-20.80 | $-0.21 | needs ~3048 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11781 | 173 | 170 | 0 | 99.81c | $+1.46 | $+0.09 | needs ~2505 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14744 | 481 | 470 | 5 | 99.27c | $-17.03 | $-0.36 | needs ~852 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18051 | 3645 | 3602 | 35 | 98.91c | $+4.19 | $+0.01 | needs ~825 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11600 | 1335 | 1308 | 4 | 99.69c | $-13.73 | $-0.11 | needs ~2649 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17724 | 758 | 745 | 5 | 99.26c | $-3.38 | $-0.05 | needs ~728 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7105 | 7067 | 7025 | 510 | 92.71c | $-280.26 | $-0.43 | needs ~798 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14744 | 998 | 940 | 4 | 99.70c | $-138.56 | $-0.15 | needs ~1920 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11781 | 173 | 164 | 0 | 99.82c | $+27.47 | $+0.17 | needs ~1219 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14744 | 481 | 430 | 5 | 99.27c | $-183.59 | $-0.41 | needs ~831 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18051 | 3645 | 3500 | 35 | 98.94c | $+41.52 | $+0.01 | needs ~754 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11600 | 1335 | 1271 | 4 | 99.70c | $-41.18 | $-0.03 | needs ~1538 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17724 | 758 | 727 | 5 | 99.27c | $+8.13 | $+0.01 | needs ~587 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7105 | 7067 | 6966 | 510 | 92.83c | $-3438.79 | $-0.53 | needs ~868 more bets with no loss |

