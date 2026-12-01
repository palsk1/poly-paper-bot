# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10490 coin-windows from 2026-11-10T10:30 to 2026-12-01T16:00 UTC (1432 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **172 of 10490** windows. Reading the Kalshi book takes about 140 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7368 | 580 | 563 | 2 | 99.64c | $-6.10 | $-0.11 | needs ~1581 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5996 | 103 | 101 | 0 | 99.79c | $+1.06 | $+0.10 | needs ~2095 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7368 | 300 | 290 | 3 | 99.21c | $-7.90 | $-0.27 | needs ~588 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8927 | 2034 | 2013 | 24 | 98.85c | $-29.65 | $-0.15 | needs ~993 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5906 | 757 | 740 | 3 | 99.70c | $-15.66 | $-0.21 | needs ~2695 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8778 | 431 | 423 | 3 | 99.04c | $+5.48 | $+0.13 | needs ~365 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3542 | 3521 | 3500 | 243 | 92.88c | $-88.62 | $-0.27 | needs ~420 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7368 | 580 | 548 | 2 | 99.65c | $-21.75 | $-0.04 | needs ~1079 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5996 | 103 | 98 | 0 | 99.80c | $+17.99 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7368 | 300 | 264 | 3 | 99.20c | $-88.21 | $-0.32 | needs ~567 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8927 | 2034 | 1967 | 24 | 98.88c | $-304.78 | $-0.15 | needs ~963 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5906 | 757 | 724 | 3 | 99.71c | $-102.68 | $-0.14 | needs ~1717 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8778 | 431 | 412 | 3 | 99.06c | $+77.66 | $+0.19 | needs ~309 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3542 | 3521 | 3472 | 243 | 93.02c | $-1232.62 | $-0.38 | needs ~465 more bets with no loss |

