# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18779 coin-windows from 2026-11-10T10:30 to 2026-12-22T07:00 UTC (2353 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **265 of 18779** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12984 | 876 | 850 | 4 | 99.69c | $-22.50 | $-0.26 | needs ~3015 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10408 | 147 | 144 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2288 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12984 | 438 | 428 | 5 | 99.27c | $-19.97 | $-0.47 | needs ~895 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15840 | 3250 | 3212 | 32 | 98.90c | $-1.15 | $-0.00 | needs ~841 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10232 | 1153 | 1128 | 3 | 99.71c | $-9.39 | $-0.08 | needs ~2507 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15559 | 653 | 641 | 5 | 99.18c | $-5.06 | $-0.08 | needs ~674 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6197 | 6163 | 6123 | 455 | 92.67c | $-329.78 | $-0.58 | needs ~845 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12984 | 876 | 821 | 4 | 99.69c | $-164.59 | $-0.20 | needs ~1958 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10408 | 147 | 139 | 0 | 99.81c | $+24.39 | $+0.17 | needs ~1177 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12984 | 438 | 391 | 5 | 99.27c | $-211.85 | $-0.52 | needs ~872 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15840 | 3250 | 3119 | 32 | 98.93c | $-20.82 | $-0.01 | needs ~786 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10232 | 1153 | 1092 | 3 | 99.72c | $-11.99 | $-0.01 | needs ~1421 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15559 | 653 | 623 | 5 | 99.20c | $-16.74 | $-0.03 | needs ~562 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6197 | 6163 | 6065 | 455 | 92.80c | $-3922.14 | $-0.69 | needs ~915 more bets with no loss |

