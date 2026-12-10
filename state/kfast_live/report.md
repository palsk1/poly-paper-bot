# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14207 coin-windows from 2026-11-10T10:30 to 2026-12-10T19:00 UTC (1845 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **197 of 14207** windows. Reading the Kalshi book takes about 146 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9971 | 677 | 657 | 2 | 99.67c | $-5.08 | $-0.08 | needs ~1672 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8068 | 109 | 107 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2220 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9971 | 348 | 338 | 3 | 99.24c | $-5.14 | $-0.15 | needs ~571 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12072 | 2549 | 2521 | 24 | 98.92c | $+6.23 | $+0.02 | needs ~690 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7933 | 901 | 879 | 3 | 99.72c | $-14.70 | $-0.17 | needs ~2942 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11877 | 505 | 496 | 3 | 99.12c | $+7.83 | $+0.16 | needs ~371 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4646 | 4620 | 4590 | 328 | 92.77c | $-162.71 | $-0.38 | needs ~562 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9971 | 677 | 639 | 2 | 99.67c | $-4.47 | $-0.01 | needs ~1086 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8068 | 109 | 104 | 0 | 99.81c | $+18.53 | $+0.18 | needs ~1196 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9971 | 348 | 308 | 3 | 99.23c | $-62.20 | $-0.20 | needs ~551 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12072 | 2549 | 2458 | 24 | 98.95c | $+48.10 | $+0.02 | needs ~658 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7933 | 901 | 855 | 3 | 99.73c | $-81.89 | $-0.09 | needs ~1754 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11877 | 505 | 481 | 3 | 99.13c | $+104.52 | $+0.21 | needs ~303 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4646 | 4620 | 4554 | 328 | 92.92c | $-2125.03 | $-0.50 | needs ~625 more bets with no loss |

