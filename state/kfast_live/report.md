# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24260 coin-windows from 2026-11-10T10:30 to 2026-12-30T21:00 UTC (2962 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **357 of 24260** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16552 | 1140 | 1112 | 4 | 99.69c | $-17.36 | $-0.16 | needs ~2791 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13157 | 201 | 198 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2700 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16552 | 545 | 534 | 5 | 99.26c | $-12.03 | $-0.23 | needs ~768 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20329 | 4044 | 4001 | 40 | 98.90c | $-4.78 | $-0.01 | needs ~965 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12947 | 1528 | 1500 | 4 | 99.70c | $-11.39 | $-0.08 | needs ~2667 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19960 | 864 | 850 | 6 | 99.30c | $-10.10 | $-0.12 | needs ~934 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8059 | 8014 | 7970 | 590 | 92.77c | $-483.37 | $-0.65 | needs ~1134 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16552 | 1140 | 1079 | 4 | 99.70c | $-94.16 | $-0.09 | needs ~1721 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13157 | 201 | 190 | 0 | 99.82c | $+30.87 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16552 | 545 | 487 | 5 | 99.26c | $-134.92 | $-0.27 | needs ~746 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20329 | 4044 | 3884 | 40 | 98.93c | $-40.67 | $-0.01 | needs ~870 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12947 | 1528 | 1461 | 4 | 99.71c | $-2.71 | $-0.00 | needs ~1451 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19960 | 864 | 831 | 6 | 99.31c | $-51.34 | $-0.06 | needs ~752 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8059 | 8014 | 7900 | 590 | 92.89c | $-5513.51 | $-0.74 | needs ~1208 more bets with no loss |

