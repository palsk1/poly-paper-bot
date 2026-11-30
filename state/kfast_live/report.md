# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9752 coin-windows from 2026-11-10T10:30 to 2026-11-30T00:45 UTC (1350 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **167 of 9752** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6851 | 535 | 519 | 2 | 99.64c | $-6.81 | $-0.13 | needs ~1565 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5581 | 97 | 95 | 0 | 99.79c | $+1.04 | $+0.11 | needs ~2011 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6851 | 288 | 278 | 3 | 99.21c | $-8.82 | $-0.31 | needs ~601 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8290 | 1898 | 1879 | 24 | 98.84c | $-43.37 | $-0.23 | needs ~1125 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5513 | 720 | 703 | 3 | 99.71c | $-17.32 | $-0.25 | needs ~2991 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8165 | 405 | 397 | 3 | 99.00c | $+4.93 | $+0.13 | needs ~354 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3287 | 3268 | 3248 | 230 | 92.81c | $-105.40 | $-0.35 | needs ~434 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6851 | 535 | 504 | 2 | 99.64c | $-32.20 | $-0.06 | needs ~1088 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5581 | 97 | 92 | 0 | 99.80c | $+17.27 | $+0.19 | needs ~1143 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6851 | 288 | 253 | 3 | 99.21c | $-97.10 | $-0.37 | needs ~579 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8290 | 1898 | 1835 | 24 | 98.87c | $-436.68 | $-0.24 | needs ~1086 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5513 | 720 | 687 | 3 | 99.72c | $-121.95 | $-0.18 | needs ~1883 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8165 | 405 | 387 | 3 | 99.02c | $+70.56 | $+0.18 | needs ~304 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3287 | 3268 | 3221 | 230 | 92.94c | $-1367.81 | $-0.45 | needs ~474 more bets with no loss |

