# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17582 coin-windows from 2026-11-10T10:30 to 2026-12-19T14:45 UTC (2220 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **250 of 17582** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12186 | 805 | 781 | 4 | 99.68c | $-23.54 | $-0.30 | needs ~2995 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9801 | 141 | 138 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12186 | 409 | 399 | 5 | 99.26c | $-21.59 | $-0.54 | needs ~906 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14839 | 3061 | 3025 | 31 | 98.88c | $-4.37 | $-0.01 | needs ~848 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9628 | 1075 | 1050 | 3 | 99.71c | $-11.20 | $-0.11 | needs ~2660 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14590 | 611 | 599 | 4 | 99.14c | $+4.61 | $+0.08 | needs ~466 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5794 | 5762 | 5725 | 424 | 92.60c | $-254.77 | $-0.48 | needs ~718 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12186 | 805 | 754 | 4 | 99.69c | $-180.22 | $-0.24 | needs ~1982 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9801 | 141 | 133 | 0 | 99.81c | $+23.67 | $+0.18 | needs ~1165 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12186 | 409 | 364 | 5 | 99.26c | $-228.06 | $-0.61 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14839 | 3061 | 2938 | 31 | 98.91c | $-56.69 | $-0.02 | needs ~800 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9628 | 1075 | 1015 | 3 | 99.72c | $-35.60 | $-0.03 | needs ~1534 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14590 | 611 | 582 | 4 | 99.15c | $+76.50 | $+0.13 | needs ~381 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5794 | 5762 | 5671 | 424 | 92.73c | $-3162.00 | $-0.60 | needs ~786 more bets with no loss |

