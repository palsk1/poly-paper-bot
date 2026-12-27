# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22010 coin-windows from 2026-11-10T10:30 to 2026-12-27T06:30 UTC (2712 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **322 of 22010** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15099 | 1051 | 1023 | 4 | 99.68c | $-18.63 | $-0.18 | needs ~2782 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12042 | 185 | 182 | 0 | 99.81c | $+1.52 | $+0.08 | needs ~2569 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15099 | 505 | 494 | 5 | 99.25c | $-14.28 | $-0.29 | needs ~787 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18495 | 3748 | 3705 | 36 | 98.90c | $+5.39 | $+0.01 | needs ~821 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11857 | 1412 | 1384 | 4 | 99.69c | $-12.52 | $-0.09 | needs ~2617 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18159 | 790 | 777 | 5 | 99.27c | $-2.03 | $-0.03 | needs ~716 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7327 | 7288 | 7246 | 526 | 92.74c | $-316.22 | $-0.47 | needs ~861 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15099 | 1051 | 993 | 4 | 99.69c | $-113.09 | $-0.11 | needs ~1756 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12042 | 185 | 176 | 0 | 99.82c | $+29.09 | $+0.16 | needs ~1224 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15099 | 505 | 452 | 5 | 99.25c | $-156.63 | $-0.33 | needs ~766 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18495 | 3748 | 3599 | 36 | 98.93c | $+56.03 | $+0.02 | needs ~744 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11857 | 1412 | 1347 | 4 | 99.70c | $-22.95 | $-0.02 | needs ~1483 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18159 | 790 | 759 | 5 | 99.28c | $+24.07 | $+0.03 | needs ~571 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7327 | 7288 | 7184 | 526 | 92.87c | $-3808.66 | $-0.57 | needs ~933 more bets with no loss |

