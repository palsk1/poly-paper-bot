# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16853 coin-windows from 2026-11-10T10:30 to 2026-12-17T21:45 UTC (2139 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **239 of 16853** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11691 | 779 | 755 | 4 | 99.68c | $-23.78 | $-0.31 | needs ~2950 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9414 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11691 | 392 | 382 | 5 | 99.25c | $-22.46 | $-0.59 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14228 | 2964 | 2930 | 30 | 98.88c | $-2.41 | $-0.01 | needs ~815 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9256 | 1037 | 1013 | 3 | 99.71c | $-11.74 | $-0.12 | needs ~2675 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13986 | 589 | 578 | 4 | 99.12c | $+4.13 | $+0.07 | needs ~461 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5576 | 5546 | 5508 | 400 | 92.67c | $-200.70 | $-0.39 | needs ~635 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11691 | 779 | 732 | 4 | 99.68c | $-184.34 | $-0.25 | needs ~1974 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9414 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11691 | 392 | 347 | 5 | 99.25c | $-236.78 | $-0.66 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14228 | 2964 | 2847 | 30 | 98.91c | $-38.07 | $-0.01 | needs ~770 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9256 | 1037 | 981 | 3 | 99.72c | $-43.43 | $-0.04 | needs ~1558 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13986 | 589 | 561 | 4 | 99.13c | $+70.39 | $+0.12 | needs ~380 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5576 | 5546 | 5459 | 400 | 92.80c | $-2600.53 | $-0.51 | needs ~703 more bets with no loss |

