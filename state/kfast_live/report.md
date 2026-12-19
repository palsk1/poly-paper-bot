# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17627 coin-windows from 2026-11-10T10:30 to 2026-12-19T19:00 UTC (2225 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **250 of 17627** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12213 | 810 | 785 | 4 | 99.68c | $-23.55 | $-0.30 | needs ~3012 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9820 | 141 | 138 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12213 | 409 | 399 | 5 | 99.26c | $-21.59 | $-0.54 | needs ~906 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14876 | 3070 | 3034 | 31 | 98.88c | $-3.90 | $-0.01 | needs ~845 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9648 | 1081 | 1056 | 3 | 99.71c | $-11.14 | $-0.11 | needs ~2664 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14626 | 611 | 599 | 4 | 99.14c | $+4.61 | $+0.08 | needs ~466 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5812 | 5780 | 5742 | 424 | 92.60c | $-244.30 | $-0.46 | needs ~702 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12213 | 810 | 758 | 4 | 99.69c | $-179.87 | $-0.23 | needs ~1987 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9820 | 141 | 133 | 0 | 99.81c | $+23.67 | $+0.18 | needs ~1165 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12213 | 409 | 364 | 5 | 99.26c | $-228.06 | $-0.61 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14876 | 3070 | 2947 | 31 | 98.91c | $-51.88 | $-0.02 | needs ~796 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9648 | 1081 | 1021 | 3 | 99.72c | $-34.52 | $-0.03 | needs ~1533 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14626 | 611 | 582 | 4 | 99.15c | $+76.50 | $+0.13 | needs ~381 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5812 | 5780 | 5688 | 424 | 92.74c | $-3057.49 | $-0.57 | needs ~770 more bets with no loss |

