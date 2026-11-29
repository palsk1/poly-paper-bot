# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9527 coin-windows from 2026-11-10T10:30 to 2026-11-29T16:00 UTC (1325 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **165 of 9527** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6667 | 524 | 508 | 2 | 99.63c | $-6.97 | $-0.14 | needs ~1557 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5419 | 95 | 93 | 0 | 99.79c | $+1.04 | $+0.11 | needs ~1969 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6667 | 283 | 273 | 3 | 99.21c | $-9.08 | $-0.33 | needs ~601 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8084 | 1867 | 1849 | 24 | 98.85c | $-46.86 | $-0.26 | needs ~1161 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5353 | 697 | 680 | 3 | 99.71c | $-17.61 | $-0.26 | needs ~2976 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7960 | 397 | 389 | 3 | 99.00c | $+4.32 | $+0.11 | needs ~360 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3239 | 3220 | 3200 | 229 | 92.78c | $-118.22 | $-0.40 | needs ~450 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6667 | 524 | 494 | 2 | 99.64c | $-34.60 | $-0.07 | needs ~1088 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5419 | 95 | 90 | 0 | 99.79c | $+17.09 | $+0.19 | needs ~1131 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6667 | 283 | 248 | 3 | 99.20c | $-99.79 | $-0.39 | needs ~579 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8084 | 1867 | 1806 | 24 | 98.88c | $-471.85 | $-0.26 | needs ~1123 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5353 | 697 | 667 | 3 | 99.72c | $-126.19 | $-0.19 | needs ~1889 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7960 | 397 | 379 | 3 | 99.01c | $+64.24 | $+0.17 | needs ~309 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3239 | 3220 | 3174 | 229 | 92.91c | $-1493.81 | $-0.50 | needs ~490 more bets with no loss |

