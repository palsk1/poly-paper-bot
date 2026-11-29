# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9059 coin-windows from 2026-11-10T10:30 to 2026-11-29T00:00 UTC (1273 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **153 of 9059** windows. Reading the Kalshi book takes about 139 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6346 | 486 | 471 | 2 | 99.63c | $-7.90 | $-0.17 | needs ~1588 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5170 | 88 | 86 | 0 | 99.80c | $+0.88 | $+0.10 | needs ~2168 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6346 | 252 | 242 | 3 | 99.19c | $-10.84 | $-0.44 | needs ~605 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7696 | 1757 | 1740 | 24 | 98.81c | $-52.95 | $-0.31 | needs ~1184 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5101 | 639 | 622 | 3 | 99.71c | $-18.59 | $-0.30 | needs ~3011 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7578 | 366 | 359 | 2 | 99.04c | $+10.11 | $+0.28 | needs ~268 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3057 | 3041 | 3022 | 213 | 92.80c | $-87.37 | $-0.31 | needs ~397 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6346 | 486 | 458 | 2 | 99.64c | $-46.08 | $-0.10 | needs ~1120 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5170 | 88 | 83 | 0 | 99.80c | $+14.98 | $+0.18 | needs ~1204 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6346 | 252 | 219 | 3 | 99.17c | $-117.27 | $-0.52 | needs ~583 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7696 | 1757 | 1699 | 24 | 98.84c | $-535.13 | $-0.31 | needs ~1152 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5101 | 639 | 610 | 3 | 99.72c | $-139.82 | $-0.23 | needs ~1929 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7578 | 366 | 351 | 2 | 99.06c | $+120.18 | $+0.34 | needs ~225 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3057 | 3041 | 2999 | 213 | 92.94c | $-1160.16 | $-0.41 | needs ~434 more bets with no loss |

