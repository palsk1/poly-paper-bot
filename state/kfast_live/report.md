# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 8816 coin-windows from 2026-11-10T10:30 to 2026-11-28T15:15 UTC (1246 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **148 of 8816** windows. Reading the Kalshi book takes about 139 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6187 | 467 | 452 | 2 | 99.64c | $-8.57 | $-0.19 | needs ~1641 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5048 | 84 | 82 | 0 | 99.79c | $+0.85 | $+0.10 | needs ~2129 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6187 | 242 | 232 | 3 | 99.19c | $-11.78 | $-0.50 | needs ~623 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7491 | 1695 | 1678 | 24 | 98.80c | $-57.43 | $-0.35 | needs ~1211 more bets with no loss |
| Buy now, 60 s left (z 4+) | 4979 | 622 | 606 | 3 | 99.71c | $-18.87 | $-0.31 | needs ~3023 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7377 | 345 | 338 | 2 | 99.03c | $+8.91 | $+0.27 | needs ~277 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 2961 | 2945 | 2926 | 208 | 92.72c | $-77.50 | $-0.28 | needs ~374 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6187 | 467 | 439 | 2 | 99.65c | $-54.06 | $-0.12 | needs ~1158 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5048 | 84 | 79 | 0 | 99.80c | $+14.43 | $+0.18 | needs ~1193 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6187 | 242 | 211 | 3 | 99.18c | $-125.85 | $-0.58 | needs ~603 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7491 | 1695 | 1638 | 24 | 98.83c | $-579.12 | $-0.35 | needs ~1178 more bets with no loss |
| Buy now, 60 s left (z 4+) | 4979 | 622 | 594 | 3 | 99.72c | $-143.85 | $-0.24 | needs ~1943 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7377 | 345 | 330 | 2 | 99.04c | $+107.17 | $+0.32 | needs ~235 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 2961 | 2945 | 2904 | 208 | 92.85c | $-1056.38 | $-0.39 | needs ~410 more bets with no loss |

