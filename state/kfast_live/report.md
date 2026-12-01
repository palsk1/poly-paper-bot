# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10562 coin-windows from 2026-11-10T10:30 to 2026-12-01T18:00 UTC (1440 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **174 of 10562** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7414 | 582 | 565 | 2 | 99.65c | $-6.09 | $-0.11 | needs ~1585 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6035 | 103 | 101 | 0 | 99.79c | $+1.06 | $+0.10 | needs ~2095 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7414 | 301 | 291 | 3 | 99.21c | $-7.85 | $-0.27 | needs ~588 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8987 | 2050 | 2029 | 24 | 98.85c | $-28.55 | $-0.14 | needs ~985 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5944 | 760 | 743 | 3 | 99.70c | $-15.64 | $-0.21 | needs ~2702 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8834 | 432 | 424 | 3 | 99.04c | $+5.52 | $+0.13 | needs ~365 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3570 | 3548 | 3527 | 245 | 92.89c | $-93.17 | $-0.28 | needs ~429 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7414 | 582 | 550 | 2 | 99.65c | $-21.48 | $-0.04 | needs ~1081 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6035 | 103 | 98 | 0 | 99.80c | $+17.99 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7414 | 301 | 265 | 3 | 99.21c | $-87.71 | $-0.32 | needs ~567 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8987 | 2050 | 1982 | 24 | 98.88c | $-294.24 | $-0.15 | needs ~955 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5944 | 760 | 727 | 3 | 99.71c | $-102.23 | $-0.14 | needs ~1718 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8834 | 432 | 413 | 3 | 99.06c | $+78.00 | $+0.19 | needs ~309 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3570 | 3548 | 3499 | 245 | 93.03c | $-1280.74 | $-0.39 | needs ~474 more bets with no loss |

