# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20354 coin-windows from 2026-11-10T10:30 to 2026-12-24T18:30 UTC (2528 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **286 of 20354** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14016 | 936 | 909 | 4 | 99.69c | $-21.76 | $-0.24 | needs ~3056 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11206 | 154 | 151 | 0 | 99.80c | $+1.40 | $+0.09 | needs ~2326 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14016 | 462 | 452 | 5 | 99.28c | $-18.54 | $-0.41 | needs ~881 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17138 | 3483 | 3441 | 35 | 98.90c | $-9.30 | $-0.03 | needs ~956 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11024 | 1227 | 1200 | 3 | 99.72c | $-8.76 | $-0.07 | needs ~2552 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16829 | 698 | 685 | 5 | 99.22c | $-4.69 | $-0.07 | needs ~708 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6717 | 6682 | 6641 | 498 | 92.64c | $-384.64 | $-0.62 | needs ~938 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14016 | 936 | 880 | 4 | 99.70c | $-153.22 | $-0.17 | needs ~1959 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11206 | 154 | 146 | 0 | 99.81c | $+25.28 | $+0.17 | needs ~1188 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14016 | 462 | 414 | 5 | 99.28c | $-198.20 | $-0.46 | needs ~861 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17138 | 3483 | 3342 | 35 | 98.93c | $-97.48 | $-0.03 | needs ~890 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11024 | 1227 | 1164 | 3 | 99.72c | $-0.17 | $-0.00 | needs ~1406 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16829 | 698 | 667 | 5 | 99.24c | $-9.62 | $-0.01 | needs ~583 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6717 | 6682 | 6583 | 498 | 92.77c | $-4478.69 | $-0.73 | needs ~1008 more bets with no loss |

