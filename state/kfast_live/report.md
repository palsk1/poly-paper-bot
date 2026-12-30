# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23963 coin-windows from 2026-11-10T10:30 to 2026-12-30T10:30 UTC (2929 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **351 of 23963** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16366 | 1131 | 1103 | 4 | 99.69c | $-17.38 | $-0.16 | needs ~2772 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13021 | 200 | 197 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2686 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16366 | 539 | 528 | 5 | 99.26c | $-12.33 | $-0.23 | needs ~770 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20083 | 4003 | 3960 | 38 | 98.90c | $+10.48 | $+0.03 | needs ~791 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12816 | 1519 | 1491 | 4 | 99.70c | $-11.48 | $-0.08 | needs ~2663 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19723 | 861 | 847 | 6 | 99.29c | $-10.12 | $-0.12 | needs ~932 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7970 | 7926 | 7882 | 580 | 92.76c | $-435.47 | $-0.59 | needs ~1058 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16366 | 1131 | 1070 | 4 | 99.69c | $-95.07 | $-0.09 | needs ~1715 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13021 | 200 | 189 | 0 | 99.82c | $+30.78 | $+0.16 | needs ~1236 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16366 | 539 | 481 | 5 | 99.26c | $-137.92 | $-0.28 | needs ~748 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20083 | 4003 | 3846 | 38 | 98.93c | $+111.24 | $+0.03 | needs ~703 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12816 | 1519 | 1452 | 4 | 99.71c | $-4.24 | $-0.00 | needs ~1453 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19723 | 861 | 828 | 6 | 99.31c | $-51.79 | $-0.06 | needs ~750 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7970 | 7926 | 7814 | 580 | 92.88c | $-5029.42 | $-0.69 | needs ~1132 more bets with no loss |

