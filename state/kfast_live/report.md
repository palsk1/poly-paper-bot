# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 13820 coin-windows from 2026-11-10T10:30 to 2026-12-09T13:00 UTC (1802 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **194 of 13820** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9738 | 663 | 643 | 2 | 99.66c | $-5.21 | $-0.08 | needs ~1656 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7898 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9738 | 345 | 335 | 3 | 99.24c | $-5.29 | $-0.16 | needs ~571 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11762 | 2490 | 2464 | 24 | 98.91c | $+1.59 | $+0.01 | needs ~736 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7762 | 895 | 875 | 3 | 99.72c | $-14.70 | $-0.17 | needs ~2930 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11578 | 498 | 489 | 3 | 99.11c | $+7.82 | $+0.16 | needs ~366 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4502 | 4476 | 4448 | 316 | 92.78c | $-140.62 | $-0.34 | needs ~524 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9738 | 663 | 625 | 2 | 99.67c | $-6.84 | $-0.01 | needs ~1083 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7898 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9738 | 345 | 305 | 3 | 99.23c | $-63.74 | $-0.20 | needs ~552 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11762 | 2490 | 2404 | 24 | 98.95c | $+2.44 | $+0.00 | needs ~706 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7762 | 895 | 851 | 3 | 99.72c | $-82.41 | $-0.10 | needs ~1754 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11578 | 498 | 474 | 3 | 99.12c | $+103.80 | $+0.22 | needs ~300 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4502 | 4476 | 4412 | 316 | 92.92c | $-1886.38 | $-0.46 | needs ~585 more bets with no loss |

