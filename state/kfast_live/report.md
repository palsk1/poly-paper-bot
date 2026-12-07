# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12758 coin-windows from 2026-11-10T10:30 to 2026-12-07T02:15 UTC (1684 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **186 of 12758** windows. Reading the Kalshi book takes about 142 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9008 | 643 | 623 | 2 | 99.66c | $-5.39 | $-0.09 | needs ~1632 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7311 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9008 | 334 | 324 | 3 | 99.23c | $-5.86 | $-0.18 | needs ~573 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10874 | 2357 | 2331 | 24 | 98.89c | $-7.25 | $-0.03 | needs ~811 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7199 | 868 | 849 | 3 | 99.72c | $-14.85 | $-0.17 | needs ~2880 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10695 | 478 | 469 | 3 | 99.08c | $+7.65 | $+0.16 | needs ~354 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4181 | 4157 | 4129 | 292 | 92.84c | $-140.51 | $-0.36 | needs ~516 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9008 | 643 | 606 | 2 | 99.66c | $-9.89 | $-0.02 | needs ~1076 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7311 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9008 | 334 | 295 | 3 | 99.22c | $-69.09 | $-0.23 | needs ~553 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10874 | 2357 | 2277 | 24 | 98.93c | $-84.19 | $-0.04 | needs ~782 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7199 | 868 | 826 | 3 | 99.72c | $-85.85 | $-0.10 | needs ~1745 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10695 | 478 | 454 | 3 | 99.09c | $+100.62 | $+0.22 | needs ~293 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4181 | 4157 | 4096 | 292 | 92.98c | $-1841.69 | $-0.48 | needs ~573 more bets with no loss |

