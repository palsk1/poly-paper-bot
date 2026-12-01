# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10238 coin-windows from 2026-11-10T10:30 to 2026-12-01T02:00 UTC (1404 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **170 of 10238** windows. Reading the Kalshi book takes about 139 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7197 | 565 | 548 | 2 | 99.64c | $-6.17 | $-0.11 | needs ~1549 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5862 | 101 | 99 | 0 | 99.79c | $+1.04 | $+0.10 | needs ~2095 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7197 | 299 | 289 | 3 | 99.21c | $-7.94 | $-0.27 | needs ~588 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8711 | 1987 | 1967 | 24 | 98.84c | $-34.29 | $-0.18 | needs ~1037 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5776 | 748 | 731 | 3 | 99.70c | $-15.67 | $-0.21 | needs ~2665 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8570 | 422 | 414 | 3 | 99.03c | $+5.30 | $+0.13 | needs ~361 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3450 | 3429 | 3408 | 242 | 92.87c | $-137.01 | $-0.43 | needs ~491 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7197 | 565 | 533 | 2 | 99.65c | $-23.74 | $-0.04 | needs ~1068 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5862 | 101 | 96 | 0 | 99.80c | $+17.63 | $+0.18 | needs ~1166 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7197 | 299 | 263 | 3 | 99.20c | $-88.67 | $-0.33 | needs ~567 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8711 | 1987 | 1921 | 24 | 98.88c | $-349.22 | $-0.18 | needs ~1004 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5776 | 748 | 715 | 3 | 99.70c | $-103.58 | $-0.14 | needs ~1707 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8570 | 422 | 403 | 3 | 99.04c | $+75.52 | $+0.19 | needs ~306 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3450 | 3429 | 3380 | 242 | 93.01c | $-1703.90 | $-0.54 | needs ~535 more bets with no loss |

