# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14549 coin-windows from 2026-11-10T10:30 to 2026-12-11T14:00 UTC (1883 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **202 of 14549** windows. Reading the Kalshi book takes about 146 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10209 | 687 | 667 | 2 | 99.67c | $-5.02 | $-0.08 | needs ~1688 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8251 | 110 | 108 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2241 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10209 | 351 | 341 | 3 | 99.24c | $-4.99 | $-0.15 | needs ~570 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12361 | 2600 | 2571 | 24 | 98.90c | $+15.62 | $+0.06 | needs ~581 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8114 | 920 | 898 | 3 | 99.72c | $-14.39 | $-0.16 | needs ~2928 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12165 | 513 | 503 | 3 | 99.12c | $+8.45 | $+0.17 | needs ~363 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4748 | 4722 | 4692 | 335 | 92.78c | $-166.70 | $-0.38 | needs ~572 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10209 | 687 | 649 | 2 | 99.68c | $-3.01 | $-0.00 | needs ~1090 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8251 | 110 | 105 | 0 | 99.81c | $+18.62 | $+0.18 | needs ~1201 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10209 | 351 | 311 | 3 | 99.24c | $-60.70 | $-0.19 | needs ~551 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12361 | 2600 | 2505 | 24 | 98.93c | $+142.88 | $+0.06 | needs ~548 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8114 | 920 | 874 | 3 | 99.73c | $-77.23 | $-0.09 | needs ~1736 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12165 | 513 | 488 | 3 | 99.13c | $+111.17 | $+0.23 | needs ~294 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4748 | 4722 | 4655 | 335 | 92.93c | $-2177.19 | $-0.50 | needs ~636 more bets with no loss |

