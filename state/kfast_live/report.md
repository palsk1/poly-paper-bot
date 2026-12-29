# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23423 coin-windows from 2026-11-10T10:30 to 2026-12-29T14:45 UTC (2869 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **342 of 23423** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16013 | 1114 | 1086 | 4 | 99.69c | $-17.73 | $-0.16 | needs ~2789 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12748 | 199 | 196 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2691 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16013 | 529 | 518 | 5 | 99.26c | $-12.91 | $-0.25 | needs ~776 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19647 | 3944 | 3901 | 38 | 98.91c | $+3.20 | $+0.01 | needs ~868 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12545 | 1501 | 1473 | 4 | 99.70c | $-11.57 | $-0.08 | needs ~2644 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19289 | 844 | 831 | 5 | 99.30c | $-1.42 | $-0.02 | needs ~746 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7800 | 7756 | 7713 | 567 | 92.76c | $-422.32 | $-0.59 | needs ~1035 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16013 | 1114 | 1054 | 4 | 99.69c | $-99.65 | $-0.09 | needs ~1732 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12748 | 199 | 188 | 0 | 99.82c | $+30.60 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16013 | 529 | 473 | 5 | 99.25c | $-143.39 | $-0.29 | needs ~754 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19647 | 3944 | 3789 | 38 | 98.93c | $+37.38 | $+0.01 | needs ~782 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12545 | 1501 | 1436 | 4 | 99.71c | $-6.60 | $-0.00 | needs ~1454 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19289 | 844 | 813 | 5 | 99.31c | $+34.19 | $+0.04 | needs ~585 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7800 | 7756 | 7648 | 567 | 92.88c | $-4890.53 | $-0.68 | needs ~1109 more bets with no loss |

