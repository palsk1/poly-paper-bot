# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9932 coin-windows from 2026-11-10T10:30 to 2026-11-30T06:30 UTC (1370 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **168 of 9932** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6979 | 557 | 541 | 2 | 99.64c | $-6.51 | $-0.12 | needs ~1583 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5674 | 99 | 97 | 0 | 99.79c | $+1.04 | $+0.11 | needs ~2053 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6979 | 295 | 285 | 3 | 99.22c | $-8.34 | $-0.29 | needs ~596 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8446 | 1945 | 1925 | 24 | 98.85c | $-39.33 | $-0.21 | needs ~1089 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5601 | 737 | 720 | 3 | 99.71c | $-16.78 | $-0.23 | needs ~2907 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8316 | 415 | 407 | 3 | 99.01c | $+5.23 | $+0.13 | needs ~357 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3361 | 3340 | 3320 | 233 | 92.86c | $-103.68 | $-0.33 | needs ~437 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6979 | 557 | 526 | 2 | 99.65c | $-27.39 | $-0.05 | needs ~1089 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5674 | 99 | 94 | 0 | 99.80c | $+17.45 | $+0.18 | needs ~1155 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6979 | 295 | 260 | 3 | 99.21c | $-92.24 | $-0.34 | needs ~575 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8446 | 1945 | 1880 | 24 | 98.88c | $-395.00 | $-0.21 | needs ~1049 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5601 | 737 | 704 | 3 | 99.72c | $-115.51 | $-0.16 | needs ~1837 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8316 | 415 | 397 | 3 | 99.03c | $+74.32 | $+0.19 | needs ~304 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3361 | 3340 | 3293 | 233 | 93.00c | $-1356.69 | $-0.44 | needs ~478 more bets with no loss |

