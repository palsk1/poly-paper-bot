# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16916 coin-windows from 2026-11-10T10:30 to 2026-12-18T01:30 UTC (2146 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **241 of 16916** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11742 | 783 | 759 | 4 | 99.68c | $-23.69 | $-0.31 | needs ~2945 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9461 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11742 | 393 | 383 | 5 | 99.25c | $-22.37 | $-0.58 | needs ~905 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14291 | 2975 | 2941 | 30 | 98.87c | $-0.48 | $-0.00 | needs ~794 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9291 | 1042 | 1018 | 3 | 99.71c | $-11.72 | $-0.12 | needs ~2684 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14045 | 593 | 582 | 4 | 99.12c | $+4.18 | $+0.07 | needs ~463 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5591 | 5561 | 5523 | 400 | 92.68c | $-197.74 | $-0.38 | needs ~633 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11742 | 783 | 736 | 4 | 99.68c | $-183.25 | $-0.25 | needs ~1971 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9461 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11742 | 393 | 348 | 5 | 99.25c | $-235.96 | $-0.65 | needs ~881 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14291 | 2975 | 2858 | 30 | 98.90c | $-18.47 | $-0.01 | needs ~748 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9291 | 1042 | 985 | 3 | 99.72c | $-42.82 | $-0.04 | needs ~1559 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14045 | 593 | 565 | 4 | 99.14c | $+71.14 | $+0.12 | needs ~382 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5591 | 5561 | 5474 | 400 | 92.82c | $-2572.92 | $-0.50 | needs ~700 more bets with no loss |

