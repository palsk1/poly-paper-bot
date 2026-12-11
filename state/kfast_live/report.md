# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14504 coin-windows from 2026-11-10T10:30 to 2026-12-11T12:45 UTC (1878 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **202 of 14504** windows. Reading the Kalshi book takes about 146 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10175 | 685 | 665 | 2 | 99.67c | $-5.03 | $-0.08 | needs ~1684 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8226 | 110 | 108 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2241 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10175 | 351 | 341 | 3 | 99.24c | $-4.99 | $-0.15 | needs ~570 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12323 | 2594 | 2565 | 24 | 98.90c | $+15.26 | $+0.06 | needs ~584 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8087 | 917 | 895 | 3 | 99.72c | $-14.40 | $-0.16 | needs ~2920 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12128 | 512 | 502 | 3 | 99.12c | $+8.44 | $+0.17 | needs ~362 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4735 | 4709 | 4679 | 335 | 92.78c | $-175.75 | $-0.40 | needs ~585 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10175 | 685 | 647 | 2 | 99.67c | $-3.28 | $-0.01 | needs ~1089 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8226 | 110 | 105 | 0 | 99.81c | $+18.62 | $+0.18 | needs ~1201 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10175 | 351 | 311 | 3 | 99.24c | $-60.70 | $-0.19 | needs ~551 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12323 | 2594 | 2500 | 24 | 98.93c | $+139.15 | $+0.06 | needs ~552 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8087 | 917 | 871 | 3 | 99.72c | $-77.59 | $-0.09 | needs ~1734 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12128 | 512 | 487 | 3 | 99.13c | $+110.99 | $+0.23 | needs ~294 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4735 | 4709 | 4642 | 335 | 92.93c | $-2266.12 | $-0.52 | needs ~649 more bets with no loss |

