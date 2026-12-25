# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20957 coin-windows from 2026-11-10T10:30 to 2026-12-25T18:00 UTC (2595 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **294 of 20957** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14435 | 960 | 933 | 4 | 99.70c | $-21.69 | $-0.23 | needs ~3121 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11534 | 158 | 155 | 0 | 99.81c | $+1.40 | $+0.09 | needs ~2388 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14435 | 469 | 458 | 5 | 99.28c | $-18.23 | $-0.40 | needs ~879 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17653 | 3559 | 3516 | 35 | 98.90c | $-1.98 | $-0.01 | needs ~882 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11352 | 1271 | 1244 | 3 | 99.72c | $-8.41 | $-0.07 | needs ~2583 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17336 | 725 | 712 | 5 | 99.24c | $-4.24 | $-0.06 | needs ~722 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6901 | 6864 | 6823 | 505 | 92.68c | $-351.27 | $-0.55 | needs ~897 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14435 | 960 | 904 | 4 | 99.70c | $-150.43 | $-0.16 | needs ~1979 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11534 | 158 | 150 | 0 | 99.81c | $+25.64 | $+0.17 | needs ~1201 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14435 | 469 | 419 | 5 | 99.28c | $-195.38 | $-0.45 | needs ~859 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17653 | 3559 | 3415 | 35 | 98.93c | $-22.41 | $-0.01 | needs ~813 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11352 | 1271 | 1208 | 3 | 99.73c | $+6.99 | $+0.01 | needs ~1396 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17336 | 725 | 694 | 5 | 99.26c | $-2.88 | $-0.00 | needs ~589 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6901 | 6864 | 6765 | 505 | 92.80c | $-4145.37 | $-0.65 | needs ~967 more bets with no loss |

