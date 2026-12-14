# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15413 coin-windows from 2026-11-10T10:30 to 2026-12-14T11:30 UTC (1979 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **217 of 15413** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10774 | 743 | 719 | 3 | 99.67c | $-14.18 | $-0.20 | needs ~2300 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8713 | 130 | 127 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2067 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10774 | 377 | 367 | 4 | 99.25c | $-13.35 | $-0.36 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13056 | 2762 | 2730 | 26 | 98.89c | $+13.28 | $+0.05 | needs ~624 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8568 | 983 | 960 | 3 | 99.71c | $-12.57 | $-0.13 | needs ~2702 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12843 | 554 | 544 | 3 | 99.14c | $+10.39 | $+0.19 | needs ~347 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5084 | 5058 | 5024 | 363 | 92.74c | $-200.05 | $-0.43 | needs ~627 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10774 | 743 | 699 | 3 | 99.68c | $-91.02 | $-0.13 | needs ~1523 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8713 | 130 | 124 | 0 | 99.80c | $+22.76 | $+0.18 | needs ~1135 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10774 | 377 | 335 | 4 | 99.25c | $-144.84 | $-0.42 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13056 | 2762 | 2657 | 26 | 98.92c | $+119.23 | $+0.04 | needs ~586 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8568 | 983 | 935 | 3 | 99.72c | $-55.34 | $-0.06 | needs ~1604 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12843 | 554 | 528 | 3 | 99.15c | $+132.89 | $+0.25 | needs ~275 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5084 | 5058 | 4984 | 363 | 92.88c | $-2541.31 | $-0.54 | needs ~694 more bets with no loss |

