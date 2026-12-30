# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23675 coin-windows from 2026-11-10T10:30 to 2026-12-30T00:45 UTC (2897 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **349 of 23675** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16164 | 1125 | 1097 | 4 | 99.69c | $-17.41 | $-0.16 | needs ~2762 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12861 | 199 | 196 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2691 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16164 | 537 | 526 | 5 | 99.26c | $-12.43 | $-0.24 | needs ~771 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19838 | 3977 | 3934 | 38 | 98.91c | $+6.79 | $+0.02 | needs ~831 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12656 | 1507 | 1479 | 4 | 99.70c | $-11.57 | $-0.08 | needs ~2655 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19485 | 855 | 842 | 6 | 99.29c | $-10.41 | $-0.12 | needs ~937 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7897 | 7853 | 7809 | 577 | 92.76c | $-449.92 | $-0.62 | needs ~1077 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16164 | 1125 | 1065 | 4 | 99.69c | $-95.80 | $-0.09 | needs ~1714 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12861 | 199 | 188 | 0 | 99.82c | $+30.60 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16164 | 537 | 479 | 5 | 99.26c | $-138.92 | $-0.28 | needs ~748 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19838 | 3977 | 3822 | 38 | 98.93c | $+73.76 | $+0.02 | needs ~744 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12656 | 1507 | 1442 | 4 | 99.71c | $-6.06 | $-0.00 | needs ~1456 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19485 | 855 | 824 | 6 | 99.31c | $-55.13 | $-0.07 | needs ~757 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7897 | 7853 | 7742 | 577 | 92.87c | $-5170.90 | $-0.71 | needs ~1151 more bets with no loss |

