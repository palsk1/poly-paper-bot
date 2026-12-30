# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24008 coin-windows from 2026-11-10T10:30 to 2026-12-30T12:30 UTC (2934 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **352 of 24008** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16396 | 1132 | 1104 | 4 | 99.69c | $-17.38 | $-0.16 | needs ~2775 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13046 | 200 | 197 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2686 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16396 | 543 | 532 | 5 | 99.26c | $-12.13 | $-0.23 | needs ~769 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20119 | 4011 | 3968 | 40 | 98.91c | $-9.35 | $-0.02 | needs ~1015 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12842 | 1521 | 1493 | 4 | 99.70c | $-11.45 | $-0.08 | needs ~2663 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19755 | 861 | 847 | 6 | 99.29c | $-10.12 | $-0.12 | needs ~932 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7980 | 7936 | 7892 | 581 | 92.76c | $-439.83 | $-0.60 | needs ~1065 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16396 | 1132 | 1071 | 4 | 99.69c | $-94.98 | $-0.09 | needs ~1715 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13046 | 200 | 189 | 0 | 99.82c | $+30.78 | $+0.16 | needs ~1236 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16396 | 543 | 485 | 5 | 99.26c | $-135.92 | $-0.27 | needs ~747 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20119 | 4011 | 3854 | 40 | 98.93c | $-86.92 | $-0.02 | needs ~922 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12842 | 1521 | 1454 | 4 | 99.71c | $-3.88 | $-0.00 | needs ~1452 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19755 | 861 | 828 | 6 | 99.31c | $-51.79 | $-0.06 | needs ~750 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7980 | 7936 | 7824 | 581 | 92.88c | $-5074.49 | $-0.69 | needs ~1139 more bets with no loss |

