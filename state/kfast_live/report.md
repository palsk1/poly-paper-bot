# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14252 coin-windows from 2026-11-10T10:30 to 2026-12-10T20:15 UTC (1850 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **197 of 14252** windows. Reading the Kalshi book takes about 146 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9996 | 678 | 658 | 2 | 99.67c | $-5.08 | $-0.08 | needs ~1675 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8086 | 109 | 107 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2220 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9996 | 348 | 338 | 3 | 99.24c | $-5.14 | $-0.15 | needs ~571 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12110 | 2559 | 2531 | 24 | 98.91c | $+7.78 | $+0.03 | needs ~672 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7947 | 901 | 879 | 3 | 99.72c | $-14.70 | $-0.17 | needs ~2942 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11916 | 508 | 498 | 3 | 99.12c | $+7.83 | $+0.16 | needs ~373 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4665 | 4639 | 4609 | 329 | 92.79c | $-166.24 | $-0.39 | needs ~569 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9996 | 678 | 640 | 2 | 99.67c | $-4.38 | $-0.01 | needs ~1087 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8086 | 109 | 104 | 0 | 99.81c | $+18.53 | $+0.18 | needs ~1196 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9996 | 348 | 308 | 3 | 99.23c | $-62.20 | $-0.20 | needs ~551 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12110 | 2559 | 2468 | 24 | 98.95c | $+63.95 | $+0.03 | needs ~640 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7947 | 901 | 855 | 3 | 99.73c | $-81.89 | $-0.09 | needs ~1754 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11916 | 508 | 483 | 3 | 99.14c | $+104.70 | $+0.21 | needs ~304 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4665 | 4639 | 4572 | 329 | 92.93c | $-2160.08 | $-0.50 | needs ~631 more bets with no loss |

