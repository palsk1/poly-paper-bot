# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9725 coin-windows from 2026-11-10T10:30 to 2026-11-30T00:00 UTC (1347 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **167 of 9725** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6828 | 533 | 517 | 2 | 99.64c | $-6.83 | $-0.13 | needs ~1562 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5563 | 97 | 95 | 0 | 99.79c | $+1.04 | $+0.11 | needs ~2011 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6828 | 288 | 278 | 3 | 99.21c | $-8.82 | $-0.31 | needs ~601 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8265 | 1895 | 1876 | 24 | 98.84c | $-43.44 | $-0.23 | needs ~1124 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5495 | 716 | 699 | 3 | 99.71c | $-17.32 | $-0.25 | needs ~2974 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8140 | 405 | 397 | 3 | 99.00c | $+4.93 | $+0.13 | needs ~354 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3282 | 3263 | 3243 | 230 | 92.80c | $-105.81 | $-0.35 | needs ~434 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6828 | 533 | 503 | 2 | 99.64c | $-32.51 | $-0.06 | needs ~1088 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5563 | 97 | 92 | 0 | 99.80c | $+17.27 | $+0.19 | needs ~1143 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6828 | 288 | 253 | 3 | 99.21c | $-97.10 | $-0.37 | needs ~579 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8265 | 1895 | 1832 | 24 | 98.87c | $-437.47 | $-0.24 | needs ~1085 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5495 | 716 | 683 | 3 | 99.72c | $-122.31 | $-0.18 | needs ~1877 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8140 | 405 | 387 | 3 | 99.02c | $+70.56 | $+0.18 | needs ~304 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3282 | 3263 | 3217 | 230 | 92.93c | $-1372.10 | $-0.45 | needs ~474 more bets with no loss |

