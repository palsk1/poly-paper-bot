# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15980 coin-windows from 2026-11-10T10:30 to 2026-12-16T09:15 UTC (2042 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **228 of 15980** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11151 | 758 | 734 | 3 | 99.68c | $-14.12 | $-0.19 | needs ~2337 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9009 | 134 | 131 | 0 | 99.80c | $+1.33 | $+0.10 | needs ~2132 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11151 | 383 | 373 | 4 | 99.25c | $-13.05 | $-0.35 | needs ~734 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13526 | 2837 | 2805 | 26 | 98.88c | $+23.27 | $+0.08 | needs ~519 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8866 | 1008 | 984 | 3 | 99.72c | $-12.49 | $-0.13 | needs ~2752 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13307 | 575 | 565 | 3 | 99.15c | $+11.56 | $+0.21 | needs ~335 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5271 | 5243 | 5208 | 377 | 92.72c | $-203.53 | $-0.42 | needs ~635 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11151 | 758 | 714 | 3 | 99.68c | $-89.12 | $-0.12 | needs ~1535 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9009 | 134 | 128 | 0 | 99.80c | $+23.12 | $+0.18 | needs ~1151 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11151 | 383 | 340 | 4 | 99.25c | $-142.15 | $-0.40 | needs ~714 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13526 | 2837 | 2727 | 26 | 98.91c | $+217.58 | $+0.08 | needs ~482 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8866 | 1008 | 957 | 3 | 99.72c | $-52.62 | $-0.05 | needs ~1611 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13307 | 575 | 548 | 3 | 99.16c | $+146.08 | $+0.26 | needs ~260 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5271 | 5243 | 5164 | 377 | 92.86c | $-2597.94 | $-0.54 | needs ~703 more bets with no loss |

