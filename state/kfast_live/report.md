# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21740 coin-windows from 2026-11-10T10:30 to 2026-12-26T22:30 UTC (2682 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **314 of 21740** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14925 | 1022 | 994 | 4 | 99.70c | $-20.54 | $-0.21 | needs ~3068 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11915 | 178 | 175 | 0 | 99.81c | $+1.48 | $+0.08 | needs ~2541 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14925 | 488 | 477 | 5 | 99.28c | $-16.67 | $-0.35 | needs ~850 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18275 | 3689 | 3646 | 36 | 98.91c | $-2.03 | $-0.01 | needs ~901 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11731 | 1375 | 1347 | 4 | 99.69c | $-13.17 | $-0.10 | needs ~2642 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17946 | 771 | 758 | 5 | 99.27c | $-3.28 | $-0.04 | needs ~737 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7215 | 7177 | 7135 | 519 | 92.72c | $-306.47 | $-0.46 | needs ~841 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14925 | 1022 | 964 | 4 | 99.70c | $-134.23 | $-0.14 | needs ~1921 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11915 | 178 | 169 | 0 | 99.82c | $+28.10 | $+0.16 | needs ~1223 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14925 | 488 | 436 | 5 | 99.27c | $-180.27 | $-0.40 | needs ~829 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18275 | 3689 | 3542 | 36 | 98.94c | $-19.22 | $-0.01 | needs ~825 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11731 | 1375 | 1310 | 4 | 99.70c | $-32.30 | $-0.02 | needs ~1513 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17946 | 771 | 740 | 5 | 99.28c | $+10.21 | $+0.01 | needs ~593 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7215 | 7177 | 7075 | 519 | 92.85c | $-3707.27 | $-0.56 | needs ~913 more bets with no loss |

