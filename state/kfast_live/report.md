# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17492 coin-windows from 2026-11-10T10:30 to 2026-12-19T10:30 UTC (2210 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **250 of 17492** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12133 | 799 | 775 | 4 | 99.68c | $-23.55 | $-0.30 | needs ~2975 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9762 | 141 | 138 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12133 | 408 | 398 | 5 | 99.26c | $-21.64 | $-0.54 | needs ~906 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14763 | 3045 | 3011 | 31 | 98.88c | $-5.73 | $-0.02 | needs ~863 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9589 | 1070 | 1045 | 3 | 99.71c | $-11.26 | $-0.11 | needs ~2660 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14517 | 606 | 594 | 4 | 99.13c | $+4.58 | $+0.08 | needs ~462 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5762 | 5730 | 5693 | 422 | 92.60c | $-256.92 | $-0.48 | needs ~720 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12133 | 799 | 748 | 4 | 99.69c | $-180.85 | $-0.24 | needs ~1974 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9762 | 141 | 133 | 0 | 99.81c | $+23.67 | $+0.18 | needs ~1165 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12133 | 408 | 363 | 5 | 99.26c | $-228.56 | $-0.61 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14763 | 3045 | 2924 | 31 | 98.91c | $-69.60 | $-0.02 | needs ~814 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9589 | 1070 | 1010 | 3 | 99.72c | $-36.55 | $-0.04 | needs ~1536 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14517 | 606 | 577 | 4 | 99.15c | $+75.77 | $+0.13 | needs ~379 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5762 | 5730 | 5639 | 422 | 92.73c | $-3182.69 | $-0.60 | needs ~788 more bets with no loss |

