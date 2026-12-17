# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16736 coin-windows from 2026-11-10T10:30 to 2026-12-17T18:30 UTC (2126 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **239 of 16736** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11619 | 776 | 752 | 4 | 99.68c | $-23.84 | $-0.32 | needs ~2952 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9359 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11619 | 390 | 380 | 5 | 99.25c | $-22.56 | $-0.59 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14134 | 2943 | 2909 | 30 | 98.88c | $-5.36 | $-0.02 | needs ~846 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9196 | 1036 | 1012 | 3 | 99.71c | $-11.74 | $-0.12 | needs ~2672 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13895 | 587 | 576 | 4 | 99.12c | $+3.89 | $+0.07 | needs ~465 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5533 | 5503 | 5466 | 399 | 92.66c | $-217.60 | $-0.43 | needs ~660 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11619 | 776 | 729 | 4 | 99.68c | $-185.16 | $-0.25 | needs ~1976 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9359 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11619 | 390 | 345 | 5 | 99.25c | $-237.83 | $-0.67 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14134 | 2943 | 2827 | 30 | 98.91c | $-67.41 | $-0.02 | needs ~802 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9196 | 1036 | 981 | 3 | 99.72c | $-43.48 | $-0.04 | needs ~1558 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13895 | 587 | 559 | 4 | 99.14c | $+67.95 | $+0.12 | needs ~384 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5533 | 5503 | 5418 | 399 | 92.80c | $-2768.55 | $-0.55 | needs ~728 more bets with no loss |

