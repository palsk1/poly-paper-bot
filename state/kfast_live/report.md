# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15908 coin-windows from 2026-11-10T10:30 to 2026-12-16T07:15 UTC (2034 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **228 of 15908** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11094 | 752 | 728 | 3 | 99.67c | $-14.12 | $-0.19 | needs ~2318 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8962 | 132 | 129 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2100 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11094 | 383 | 373 | 4 | 99.25c | $-13.05 | $-0.35 | needs ~734 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13462 | 2829 | 2797 | 26 | 98.88c | $+22.37 | $+0.08 | needs ~528 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8818 | 1007 | 983 | 3 | 99.72c | $-12.49 | $-0.13 | needs ~2749 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13243 | 574 | 564 | 3 | 99.14c | $+11.55 | $+0.21 | needs ~334 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5251 | 5223 | 5188 | 376 | 92.71c | $-203.80 | $-0.42 | needs ~635 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11094 | 752 | 708 | 3 | 99.68c | $-89.66 | $-0.13 | needs ~1528 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8962 | 132 | 126 | 0 | 99.80c | $+22.94 | $+0.18 | needs ~1143 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11094 | 383 | 340 | 4 | 99.25c | $-142.15 | $-0.40 | needs ~714 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13462 | 2829 | 2719 | 26 | 98.91c | $+209.06 | $+0.08 | needs ~490 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8818 | 1007 | 956 | 3 | 99.72c | $-52.71 | $-0.05 | needs ~1610 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13243 | 574 | 547 | 3 | 99.16c | $+145.90 | $+0.26 | needs ~260 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5251 | 5223 | 5145 | 376 | 92.85c | $-2598.44 | $-0.54 | needs ~702 more bets with no loss |

