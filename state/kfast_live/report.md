# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22919 coin-windows from 2026-11-10T10:30 to 2026-12-28T21:15 UTC (2813 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **334 of 22919** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15695 | 1094 | 1066 | 4 | 99.69c | $-18.05 | $-0.17 | needs ~2794 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12509 | 196 | 193 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2649 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15695 | 521 | 510 | 5 | 99.26c | $-13.39 | $-0.26 | needs ~780 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19248 | 3872 | 3829 | 37 | 98.91c | $+5.13 | $+0.01 | needs ~840 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12315 | 1471 | 1443 | 4 | 99.70c | $-11.75 | $-0.08 | needs ~2615 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18896 | 824 | 811 | 5 | 99.29c | $-1.50 | $-0.02 | needs ~731 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7617 | 7576 | 7533 | 549 | 92.79c | $-382.00 | $-0.54 | needs ~972 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15695 | 1094 | 1035 | 4 | 99.69c | $-104.20 | $-0.10 | needs ~1743 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12509 | 196 | 186 | 0 | 99.82c | $+30.40 | $+0.16 | needs ~1233 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15695 | 521 | 466 | 5 | 99.25c | $-147.94 | $-0.31 | needs ~759 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19248 | 3872 | 3719 | 37 | 98.94c | $+55.51 | $+0.01 | needs ~756 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12315 | 1471 | 1406 | 4 | 99.70c | $-10.87 | $-0.01 | needs ~1455 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18896 | 824 | 793 | 5 | 99.30c | $+31.75 | $+0.04 | needs ~577 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7617 | 7576 | 7470 | 549 | 92.91c | $-4477.73 | $-0.64 | needs ~1046 more bets with no loss |

