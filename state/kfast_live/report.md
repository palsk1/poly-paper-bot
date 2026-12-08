# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 13541 coin-windows from 2026-11-10T10:30 to 2026-12-08T18:30 UTC (1771 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **193 of 13541** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9547 | 659 | 639 | 2 | 99.66c | $-5.22 | $-0.08 | needs ~1648 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7740 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9547 | 342 | 332 | 3 | 99.24c | $-5.44 | $-0.16 | needs ~571 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11523 | 2451 | 2425 | 24 | 98.91c | $-0.65 | $-0.00 | needs ~754 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7613 | 888 | 869 | 3 | 99.72c | $-14.72 | $-0.17 | needs ~2916 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11341 | 493 | 484 | 3 | 99.10c | $+7.79 | $+0.16 | needs ~363 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4422 | 4397 | 4369 | 313 | 92.75c | $-153.60 | $-0.38 | needs ~540 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9547 | 659 | 621 | 2 | 99.67c | $-7.29 | $-0.01 | needs ~1080 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7740 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9547 | 342 | 302 | 3 | 99.23c | $-65.24 | $-0.21 | needs ~552 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11523 | 2451 | 2365 | 24 | 98.94c | $-19.90 | $-0.01 | needs ~723 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7613 | 888 | 845 | 3 | 99.72c | $-83.15 | $-0.10 | needs ~1751 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11341 | 493 | 469 | 3 | 99.12c | $+103.07 | $+0.22 | needs ~298 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4422 | 4397 | 4333 | 313 | 92.89c | $-2003.40 | $-0.49 | needs ~599 more bets with no loss |

