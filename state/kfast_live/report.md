# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19301 coin-windows from 2026-11-10T10:30 to 2026-12-22T23:45 UTC (2411 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **272 of 19301** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 222 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13334 | 888 | 862 | 4 | 99.69c | $-22.30 | $-0.26 | needs ~3013 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10687 | 149 | 146 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2320 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13334 | 444 | 434 | 5 | 99.27c | $-19.53 | $-0.45 | needs ~888 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16277 | 3312 | 3273 | 34 | 98.90c | $-15.14 | $-0.05 | needs ~1005 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10505 | 1172 | 1147 | 3 | 99.71c | $-9.20 | $-0.08 | needs ~2515 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15990 | 667 | 654 | 5 | 99.19c | $-4.98 | $-0.08 | needs ~684 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6342 | 6308 | 6268 | 471 | 92.64c | $-370.29 | $-0.63 | needs ~906 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13334 | 888 | 833 | 4 | 99.69c | $-161.86 | $-0.19 | needs ~1954 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10687 | 149 | 141 | 0 | 99.81c | $+24.57 | $+0.17 | needs ~1184 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13334 | 444 | 397 | 5 | 99.27c | $-207.70 | $-0.51 | needs ~866 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16277 | 3312 | 3180 | 34 | 98.93c | $-159.98 | $-0.05 | needs ~945 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10505 | 1172 | 1111 | 3 | 99.72c | $-8.54 | $-0.01 | needs ~1415 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15990 | 667 | 636 | 5 | 99.21c | $-14.77 | $-0.02 | needs ~568 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6342 | 6308 | 6210 | 471 | 92.77c | $-4330.15 | $-0.74 | needs ~976 more bets with no loss |

