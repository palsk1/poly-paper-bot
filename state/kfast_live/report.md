# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16979 coin-windows from 2026-11-10T10:30 to 2026-12-18T03:15 UTC (2153 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **241 of 16979** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11791 | 785 | 761 | 4 | 99.68c | $-23.65 | $-0.31 | needs ~2944 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9507 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11791 | 395 | 385 | 5 | 99.25c | $-22.28 | $-0.58 | needs ~906 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14348 | 2984 | 2950 | 30 | 98.87c | $-0.24 | $-0.00 | needs ~793 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9333 | 1042 | 1018 | 3 | 99.71c | $-11.72 | $-0.12 | needs ~2684 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14103 | 594 | 583 | 4 | 99.12c | $+4.19 | $+0.07 | needs ~464 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5605 | 5575 | 5537 | 401 | 92.69c | $-201.11 | $-0.39 | needs ~639 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11791 | 785 | 738 | 4 | 99.68c | $-182.70 | $-0.24 | needs ~1969 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9507 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11791 | 395 | 350 | 5 | 99.25c | $-235.00 | $-0.65 | needs ~882 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14348 | 2984 | 2867 | 30 | 98.91c | $-15.83 | $-0.01 | needs ~748 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9333 | 1042 | 985 | 3 | 99.72c | $-42.82 | $-0.04 | needs ~1559 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14103 | 594 | 566 | 4 | 99.14c | $+71.24 | $+0.12 | needs ~382 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5605 | 5575 | 5488 | 401 | 92.82c | $-2608.95 | $-0.51 | needs ~706 more bets with no loss |

