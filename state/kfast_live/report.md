# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9797 coin-windows from 2026-11-10T10:30 to 2026-11-30T02:45 UTC (1355 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **167 of 9797** windows. Reading the Kalshi book takes about 142 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6880 | 538 | 522 | 2 | 99.64c | $-6.80 | $-0.13 | needs ~1573 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5602 | 97 | 95 | 0 | 99.79c | $+1.04 | $+0.11 | needs ~2011 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6880 | 289 | 279 | 3 | 99.21c | $-8.77 | $-0.31 | needs ~601 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8324 | 1908 | 1889 | 24 | 98.84c | $-42.16 | $-0.22 | needs ~1112 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5532 | 720 | 703 | 3 | 99.71c | $-17.32 | $-0.25 | needs ~2991 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8197 | 406 | 398 | 3 | 99.00c | $+4.93 | $+0.12 | needs ~355 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3306 | 3287 | 3267 | 231 | 92.79c | $-97.74 | $-0.32 | needs ~422 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6880 | 538 | 507 | 2 | 99.65c | $-31.84 | $-0.06 | needs ~1091 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5602 | 97 | 92 | 0 | 99.80c | $+17.27 | $+0.19 | needs ~1143 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6880 | 289 | 254 | 3 | 99.21c | $-96.60 | $-0.37 | needs ~580 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8324 | 1908 | 1845 | 24 | 98.87c | $-424.30 | $-0.23 | needs ~1073 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5532 | 720 | 687 | 3 | 99.72c | $-121.95 | $-0.18 | needs ~1883 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8197 | 406 | 388 | 3 | 99.02c | $+70.65 | $+0.18 | needs ~304 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3306 | 3287 | 3240 | 231 | 92.93c | $-1295.75 | $-0.43 | needs ~462 more bets with no loss |

