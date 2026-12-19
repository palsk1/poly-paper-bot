# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17537 coin-windows from 2026-11-10T10:30 to 2026-12-19T11:45 UTC (2215 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **252 of 17537** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12160 | 799 | 775 | 4 | 99.68c | $-23.55 | $-0.30 | needs ~2975 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9784 | 141 | 138 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12160 | 408 | 398 | 5 | 99.26c | $-21.64 | $-0.54 | needs ~906 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14800 | 3052 | 3018 | 31 | 98.88c | $-5.01 | $-0.02 | needs ~856 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9611 | 1074 | 1049 | 3 | 99.71c | $-11.25 | $-0.11 | needs ~2668 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14552 | 609 | 597 | 4 | 99.13c | $+4.61 | $+0.08 | needs ~464 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5777 | 5745 | 5708 | 422 | 92.58c | $-236.00 | $-0.44 | needs ~688 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12160 | 799 | 748 | 4 | 99.69c | $-180.85 | $-0.24 | needs ~1974 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9784 | 141 | 133 | 0 | 99.81c | $+23.67 | $+0.18 | needs ~1165 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12160 | 408 | 363 | 5 | 99.26c | $-228.56 | $-0.61 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14800 | 3052 | 2930 | 31 | 98.91c | $-62.34 | $-0.02 | needs ~807 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9611 | 1074 | 1014 | 3 | 99.72c | $-36.10 | $-0.04 | needs ~1537 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14552 | 609 | 579 | 4 | 99.15c | $+76.28 | $+0.13 | needs ~380 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5777 | 5745 | 5654 | 422 | 92.72c | $-2976.44 | $-0.56 | needs ~756 more bets with no loss |

