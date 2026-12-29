# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23450 coin-windows from 2026-11-10T10:30 to 2026-12-29T15:30 UTC (2872 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **343 of 23450** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16031 | 1114 | 1086 | 4 | 99.69c | $-17.73 | $-0.16 | needs ~2789 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12760 | 199 | 196 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2691 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16031 | 530 | 519 | 5 | 99.26c | $-12.86 | $-0.25 | needs ~775 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19672 | 3950 | 3907 | 38 | 98.91c | $+3.35 | $+0.01 | needs ~868 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12559 | 1501 | 1473 | 4 | 99.70c | $-11.57 | $-0.08 | needs ~2644 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19310 | 845 | 832 | 5 | 99.30c | $-1.40 | $-0.02 | needs ~747 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7807 | 7763 | 7720 | 568 | 92.77c | $-428.39 | $-0.59 | needs ~1044 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16031 | 1114 | 1054 | 4 | 99.69c | $-99.65 | $-0.09 | needs ~1732 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12760 | 199 | 188 | 0 | 99.82c | $+30.60 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16031 | 530 | 474 | 5 | 99.26c | $-142.89 | $-0.29 | needs ~754 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19672 | 3950 | 3795 | 38 | 98.94c | $+39.09 | $+0.01 | needs ~781 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12559 | 1501 | 1436 | 4 | 99.71c | $-6.60 | $-0.00 | needs ~1454 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19310 | 845 | 814 | 5 | 99.32c | $+34.46 | $+0.04 | needs ~585 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7807 | 7763 | 7655 | 568 | 92.89c | $-4950.97 | $-0.69 | needs ~1119 more bets with no loss |

