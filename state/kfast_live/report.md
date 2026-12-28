# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22874 coin-windows from 2026-11-10T10:30 to 2026-12-28T20:00 UTC (2808 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **332 of 22874** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15663 | 1094 | 1066 | 4 | 99.69c | $-18.05 | $-0.17 | needs ~2794 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12481 | 196 | 193 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2649 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15663 | 521 | 510 | 5 | 99.26c | $-13.39 | $-0.26 | needs ~780 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19209 | 3870 | 3827 | 37 | 98.91c | $+5.05 | $+0.01 | needs ~841 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12288 | 1469 | 1441 | 4 | 99.70c | $-11.77 | $-0.08 | needs ~2615 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18856 | 824 | 811 | 5 | 99.29c | $-1.50 | $-0.02 | needs ~731 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7608 | 7567 | 7524 | 549 | 92.79c | $-387.63 | $-0.55 | needs ~980 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15663 | 1094 | 1035 | 4 | 99.69c | $-104.20 | $-0.10 | needs ~1743 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12481 | 196 | 186 | 0 | 99.82c | $+30.40 | $+0.16 | needs ~1233 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15663 | 521 | 466 | 5 | 99.25c | $-147.94 | $-0.31 | needs ~759 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19209 | 3870 | 3717 | 37 | 98.94c | $+54.66 | $+0.01 | needs ~757 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12288 | 1469 | 1404 | 4 | 99.70c | $-11.23 | $-0.01 | needs ~1456 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18856 | 824 | 793 | 5 | 99.30c | $+31.75 | $+0.04 | needs ~577 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7608 | 7567 | 7461 | 549 | 92.91c | $-4532.95 | $-0.65 | needs ~1054 more bets with no loss |

