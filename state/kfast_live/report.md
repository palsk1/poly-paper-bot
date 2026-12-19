# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17420 coin-windows from 2026-11-10T10:30 to 2026-12-19T06:45 UTC (2202 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **249 of 17420** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12090 | 799 | 775 | 4 | 99.68c | $-23.58 | $-0.30 | needs ~2981 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9733 | 142 | 139 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2243 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12090 | 409 | 399 | 5 | 99.26c | $-21.59 | $-0.54 | needs ~906 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14705 | 3038 | 3004 | 31 | 98.88c | $-5.42 | $-0.02 | needs ~857 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9559 | 1063 | 1038 | 3 | 99.71c | $-11.22 | $-0.11 | needs ~2634 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14461 | 606 | 594 | 4 | 99.13c | $+4.53 | $+0.08 | needs ~464 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5743 | 5712 | 5675 | 422 | 92.60c | $-269.94 | $-0.51 | needs ~739 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12090 | 799 | 748 | 4 | 99.69c | $-181.12 | $-0.24 | needs ~1978 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9733 | 142 | 134 | 0 | 99.81c | $+23.76 | $+0.18 | needs ~1169 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12090 | 409 | 364 | 5 | 99.26c | $-228.06 | $-0.61 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14705 | 3038 | 2917 | 31 | 98.91c | $-66.89 | $-0.02 | needs ~809 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9559 | 1063 | 1004 | 3 | 99.72c | $-36.82 | $-0.04 | needs ~1527 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14461 | 606 | 577 | 4 | 99.15c | $+75.38 | $+0.13 | needs ~380 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5743 | 5712 | 5621 | 422 | 92.74c | $-3312.41 | $-0.63 | needs ~807 more bets with no loss |

