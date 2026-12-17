# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16826 coin-windows from 2026-11-10T10:30 to 2026-12-17T21:00 UTC (2136 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **239 of 16826** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11670 | 778 | 754 | 4 | 99.68c | $-23.79 | $-0.32 | needs ~2948 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9399 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11670 | 391 | 381 | 5 | 99.25c | $-22.51 | $-0.59 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14204 | 2960 | 2926 | 30 | 98.87c | $-2.63 | $-0.01 | needs ~817 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9240 | 1037 | 1013 | 3 | 99.71c | $-11.74 | $-0.12 | needs ~2675 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13964 | 589 | 578 | 4 | 99.12c | $+4.13 | $+0.07 | needs ~461 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5570 | 5540 | 5502 | 400 | 92.66c | $-204.49 | $-0.40 | needs ~640 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11670 | 778 | 731 | 4 | 99.68c | $-184.52 | $-0.25 | needs ~1974 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9399 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11670 | 391 | 346 | 5 | 99.25c | $-237.28 | $-0.66 | needs ~882 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14204 | 2960 | 2843 | 30 | 98.91c | $-40.40 | $-0.01 | needs ~771 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9240 | 1037 | 981 | 3 | 99.72c | $-43.43 | $-0.04 | needs ~1558 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13964 | 589 | 561 | 4 | 99.13c | $+70.39 | $+0.12 | needs ~380 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5570 | 5540 | 5453 | 400 | 92.80c | $-2638.51 | $-0.52 | needs ~709 more bets with no loss |

