# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12200 coin-windows from 2026-11-10T10:30 to 2026-12-06T04:30 UTC (1622 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **178 of 12200** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8624 | 626 | 607 | 2 | 99.65c | $-5.62 | $-0.09 | needs ~1626 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7005 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8624 | 326 | 316 | 3 | 99.23c | $-6.33 | $-0.20 | needs ~577 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10409 | 2275 | 2249 | 24 | 98.89c | $-15.17 | $-0.07 | needs ~890 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6895 | 841 | 823 | 3 | 99.71c | $-15.00 | $-0.18 | needs ~2829 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10236 | 465 | 456 | 3 | 99.05c | $+7.61 | $+0.17 | needs ~345 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4004 | 3981 | 3955 | 280 | 92.86c | $-147.71 | $-0.40 | needs ~525 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8624 | 626 | 590 | 2 | 99.66c | $-13.60 | $-0.02 | needs ~1082 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7005 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8624 | 326 | 289 | 3 | 99.22c | $-72.97 | $-0.24 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10409 | 2275 | 2195 | 24 | 98.93c | $-163.38 | $-0.07 | needs ~859 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6895 | 841 | 801 | 3 | 99.72c | $-89.50 | $-0.11 | needs ~1735 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10236 | 465 | 442 | 3 | 99.07c | $+99.20 | $+0.22 | needs ~288 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4004 | 3981 | 3923 | 280 | 93.00c | $-1885.21 | $-0.51 | needs ~577 more bets with no loss |

