# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20912 coin-windows from 2026-11-10T10:30 to 2026-12-25T15:30 UTC (2590 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **293 of 20912** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14401 | 959 | 932 | 4 | 99.70c | $-21.69 | $-0.23 | needs ~3118 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11508 | 158 | 155 | 0 | 99.81c | $+1.40 | $+0.09 | needs ~2388 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14401 | 469 | 458 | 5 | 99.28c | $-18.23 | $-0.40 | needs ~879 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17613 | 3556 | 3513 | 35 | 98.90c | $-2.12 | $-0.01 | needs ~883 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11325 | 1267 | 1240 | 3 | 99.72c | $-8.43 | $-0.07 | needs ~2578 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17296 | 724 | 711 | 5 | 99.24c | $-4.24 | $-0.06 | needs ~721 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6891 | 6854 | 6813 | 505 | 92.67c | $-355.00 | $-0.56 | needs ~901 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14401 | 959 | 903 | 4 | 99.70c | $-150.52 | $-0.16 | needs ~1978 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11508 | 158 | 150 | 0 | 99.81c | $+25.64 | $+0.17 | needs ~1201 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14401 | 469 | 419 | 5 | 99.28c | $-195.38 | $-0.45 | needs ~859 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17613 | 3556 | 3412 | 35 | 98.93c | $-23.89 | $-0.01 | needs ~814 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11325 | 1267 | 1204 | 3 | 99.73c | $+6.45 | $+0.01 | needs ~1396 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17296 | 724 | 693 | 5 | 99.26c | $-2.97 | $-0.00 | needs ~588 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6891 | 6854 | 6755 | 505 | 92.80c | $-4183.04 | $-0.66 | needs ~972 more bets with no loss |

