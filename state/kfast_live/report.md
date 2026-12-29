# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23288 coin-windows from 2026-11-10T10:30 to 2026-12-29T11:00 UTC (2854 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **339 of 23288** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15934 | 1110 | 1082 | 4 | 99.69c | $-17.77 | $-0.16 | needs ~2786 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12693 | 198 | 195 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2677 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15934 | 528 | 517 | 5 | 99.26c | $-12.96 | $-0.25 | needs ~776 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19544 | 3927 | 3884 | 38 | 98.91c | $+2.28 | $+0.01 | needs ~876 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12493 | 1495 | 1467 | 4 | 99.70c | $-11.59 | $-0.08 | needs ~2636 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19187 | 841 | 828 | 5 | 99.30c | $-1.43 | $-0.02 | needs ~744 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7748 | 7705 | 7662 | 563 | 92.77c | $-421.67 | $-0.59 | needs ~1033 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15934 | 1110 | 1051 | 4 | 99.69c | $-100.31 | $-0.09 | needs ~1733 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12693 | 198 | 188 | 0 | 99.82c | $+30.58 | $+0.16 | needs ~1237 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15934 | 528 | 472 | 5 | 99.25c | $-143.89 | $-0.29 | needs ~754 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19544 | 3927 | 3772 | 38 | 98.93c | $+27.69 | $+0.01 | needs ~790 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12493 | 1495 | 1430 | 4 | 99.71c | $-7.31 | $-0.01 | needs ~1453 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19187 | 841 | 810 | 5 | 99.31c | $+33.90 | $+0.04 | needs ~584 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7748 | 7705 | 7598 | 563 | 92.89c | $-4880.57 | $-0.69 | needs ~1108 more bets with no loss |

