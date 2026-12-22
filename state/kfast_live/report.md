# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19274 coin-windows from 2026-11-10T10:30 to 2026-12-22T23:00 UTC (2408 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **272 of 19274** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 222 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13311 | 888 | 862 | 4 | 99.69c | $-22.30 | $-0.26 | needs ~3013 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10666 | 149 | 146 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2320 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13311 | 443 | 433 | 5 | 99.27c | $-19.58 | $-0.45 | needs ~888 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16251 | 3307 | 3268 | 34 | 98.90c | $-15.24 | $-0.05 | needs ~1004 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10486 | 1171 | 1146 | 3 | 99.71c | $-9.20 | $-0.08 | needs ~2513 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15964 | 667 | 654 | 5 | 99.19c | $-4.98 | $-0.08 | needs ~684 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6340 | 6306 | 6266 | 470 | 92.65c | $-365.23 | $-0.63 | needs ~899 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13311 | 888 | 833 | 4 | 99.69c | $-161.86 | $-0.19 | needs ~1954 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10666 | 149 | 141 | 0 | 99.81c | $+24.57 | $+0.17 | needs ~1184 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13311 | 443 | 396 | 5 | 99.27c | $-208.20 | $-0.51 | needs ~866 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16251 | 3307 | 3175 | 34 | 98.93c | $-161.05 | $-0.05 | needs ~945 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10486 | 1171 | 1110 | 3 | 99.72c | $-8.63 | $-0.01 | needs ~1414 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15964 | 667 | 636 | 5 | 99.21c | $-14.77 | $-0.02 | needs ~568 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6340 | 6306 | 6208 | 470 | 92.78c | $-4278.87 | $-0.74 | needs ~969 more bets with no loss |

