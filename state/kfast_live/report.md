# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15098 coin-windows from 2026-11-10T10:30 to 2026-12-13T10:30 UTC (1944 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **214 of 15098** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10554 | 733 | 710 | 3 | 99.67c | $-14.24 | $-0.20 | needs ~2283 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8523 | 129 | 126 | 0 | 99.79c | $+1.33 | $+0.11 | needs ~2051 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10554 | 374 | 364 | 4 | 99.25c | $-13.50 | $-0.37 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12792 | 2720 | 2690 | 26 | 98.88c | $+10.80 | $+0.04 | needs ~646 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8378 | 972 | 949 | 3 | 99.71c | $-12.62 | $-0.13 | needs ~2682 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12586 | 545 | 535 | 3 | 99.13c | $+10.31 | $+0.19 | needs ~343 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4984 | 4958 | 4925 | 354 | 92.74c | $-178.15 | $-0.39 | needs ~591 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10554 | 733 | 690 | 3 | 99.68c | $-92.35 | $-0.13 | needs ~1518 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8523 | 129 | 123 | 0 | 99.80c | $+22.67 | $+0.18 | needs ~1130 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10554 | 374 | 332 | 4 | 99.24c | $-146.34 | $-0.43 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12792 | 2720 | 2618 | 26 | 98.92c | $+93.55 | $+0.04 | needs ~611 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8378 | 972 | 924 | 3 | 99.72c | $-56.79 | $-0.06 | needs ~1600 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12586 | 545 | 519 | 3 | 99.14c | $+131.42 | $+0.25 | needs ~273 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4984 | 4958 | 4886 | 354 | 92.88c | $-2312.92 | $-0.51 | needs ~657 more bets with no loss |

