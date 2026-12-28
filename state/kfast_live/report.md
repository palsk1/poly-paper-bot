# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23009 coin-windows from 2026-11-10T10:30 to 2026-12-28T23:45 UTC (2823 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **334 of 23009** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15764 | 1095 | 1067 | 4 | 99.69c | $-18.04 | $-0.17 | needs ~2795 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12564 | 196 | 193 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2649 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15764 | 523 | 512 | 5 | 99.26c | $-13.29 | $-0.26 | needs ~780 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19326 | 3883 | 3840 | 37 | 98.91c | $+6.16 | $+0.02 | needs ~830 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12370 | 1477 | 1449 | 4 | 99.70c | $-11.73 | $-0.08 | needs ~2623 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18972 | 825 | 812 | 5 | 99.29c | $-1.50 | $-0.02 | needs ~732 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7638 | 7597 | 7554 | 553 | 92.78c | $-402.57 | $-0.57 | needs ~1003 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15764 | 1095 | 1036 | 4 | 99.69c | $-104.02 | $-0.10 | needs ~1743 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12564 | 196 | 186 | 0 | 99.82c | $+30.40 | $+0.16 | needs ~1233 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15764 | 523 | 467 | 5 | 99.25c | $-147.19 | $-0.30 | needs ~758 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19326 | 3883 | 3730 | 37 | 98.94c | $+66.16 | $+0.02 | needs ~746 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12370 | 1477 | 1412 | 4 | 99.70c | $-10.21 | $-0.01 | needs ~1456 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18972 | 825 | 794 | 5 | 99.30c | $+31.84 | $+0.04 | needs ~577 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7638 | 7597 | 7490 | 553 | 92.90c | $-4685.35 | $-0.67 | needs ~1077 more bets with no loss |

