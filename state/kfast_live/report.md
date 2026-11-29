# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9392 coin-windows from 2026-11-10T10:30 to 2026-11-29T12:15 UTC (1310 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **163 of 9392** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6583 | 518 | 502 | 2 | 99.63c | $-6.99 | $-0.14 | needs ~1542 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5358 | 94 | 92 | 0 | 99.79c | $+1.04 | $+0.11 | needs ~1947 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6583 | 282 | 272 | 3 | 99.21c | $-9.13 | $-0.33 | needs ~601 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7977 | 1839 | 1821 | 24 | 98.84c | $-49.03 | $-0.27 | needs ~1177 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5290 | 681 | 664 | 3 | 99.71c | $-17.84 | $-0.27 | needs ~2974 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7856 | 390 | 382 | 3 | 98.98c | $+4.25 | $+0.11 | needs ~355 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3182 | 3163 | 3143 | 224 | 92.82c | $-119.93 | $-0.41 | needs ~453 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6583 | 518 | 488 | 2 | 99.64c | $-35.32 | $-0.07 | needs ~1082 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5358 | 94 | 89 | 0 | 99.79c | $+17.00 | $+0.19 | needs ~1125 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6583 | 282 | 247 | 3 | 99.20c | $-100.29 | $-0.39 | needs ~579 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7977 | 1839 | 1779 | 24 | 98.87c | $-493.61 | $-0.28 | needs ~1141 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5290 | 681 | 651 | 3 | 99.72c | $-129.73 | $-0.20 | needs ~1896 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7856 | 390 | 374 | 3 | 99.00c | $+63.09 | $+0.17 | needs ~307 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3182 | 3163 | 3117 | 224 | 92.95c | $-1497.09 | $-0.51 | needs ~490 more bets with no loss |

