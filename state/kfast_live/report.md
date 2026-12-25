# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20579 coin-windows from 2026-11-10T10:30 to 2026-12-25T05:45 UTC (2553 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **289 of 20579** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14165 | 941 | 914 | 4 | 99.69c | $-21.75 | $-0.24 | needs ~3070 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11327 | 155 | 152 | 0 | 99.81c | $+1.40 | $+0.09 | needs ~2342 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14165 | 462 | 452 | 5 | 99.28c | $-18.54 | $-0.41 | needs ~881 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17325 | 3513 | 3471 | 35 | 98.89c | $-3.63 | $-0.01 | needs ~891 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11145 | 1245 | 1218 | 3 | 99.72c | $-8.48 | $-0.07 | needs ~2541 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17015 | 712 | 699 | 5 | 99.23c | $-4.25 | $-0.06 | needs ~709 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6790 | 6753 | 6712 | 503 | 92.66c | $-392.75 | $-0.63 | needs ~953 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14165 | 941 | 885 | 4 | 99.70c | $-152.68 | $-0.17 | needs ~1964 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11327 | 155 | 147 | 0 | 99.81c | $+25.37 | $+0.17 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14165 | 462 | 414 | 5 | 99.28c | $-198.20 | $-0.46 | needs ~861 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17325 | 3513 | 3372 | 35 | 98.92c | $-40.22 | $-0.01 | needs ~825 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11145 | 1245 | 1182 | 3 | 99.72c | $+4.06 | $+0.00 | needs ~1391 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17015 | 712 | 681 | 5 | 99.24c | $-4.09 | $-0.01 | needs ~581 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6790 | 6753 | 6654 | 503 | 92.78c | $-4558.76 | $-0.73 | needs ~1024 more bets with no loss |

