# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9437 coin-windows from 2026-11-10T10:30 to 2026-11-29T13:30 UTC (1315 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **163 of 9437** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6613 | 519 | 503 | 2 | 99.63c | $-6.98 | $-0.14 | needs ~1543 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5379 | 94 | 92 | 0 | 99.79c | $+1.04 | $+0.11 | needs ~1947 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6613 | 283 | 273 | 3 | 99.21c | $-9.08 | $-0.33 | needs ~601 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8016 | 1851 | 1833 | 24 | 98.84c | $-48.00 | $-0.26 | needs ~1169 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5313 | 688 | 671 | 3 | 99.71c | $-17.81 | $-0.27 | needs ~2996 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7893 | 393 | 385 | 3 | 98.99c | $+4.26 | $+0.11 | needs ~358 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3198 | 3179 | 3159 | 225 | 92.82c | $-120.02 | $-0.41 | needs ~454 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6613 | 519 | 489 | 2 | 99.64c | $-35.14 | $-0.07 | needs ~1083 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5379 | 94 | 89 | 0 | 99.79c | $+17.00 | $+0.19 | needs ~1125 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6613 | 283 | 248 | 3 | 99.20c | $-99.79 | $-0.39 | needs ~579 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8016 | 1851 | 1791 | 24 | 98.87c | $-483.31 | $-0.27 | needs ~1132 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5313 | 688 | 658 | 3 | 99.72c | $-128.83 | $-0.19 | needs ~1902 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7893 | 393 | 376 | 3 | 99.01c | $+63.44 | $+0.17 | needs ~309 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3198 | 3179 | 3133 | 225 | 92.96c | $-1502.81 | $-0.51 | needs ~492 more bets with no loss |

