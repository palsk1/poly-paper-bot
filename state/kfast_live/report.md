# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23657 coin-windows from 2026-11-10T10:30 to 2026-12-29T23:30 UTC (2895 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **348 of 23657** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16155 | 1124 | 1096 | 4 | 99.69c | $-17.47 | $-0.16 | needs ~2770 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12853 | 199 | 196 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2691 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16155 | 535 | 524 | 5 | 99.26c | $-12.51 | $-0.24 | needs ~771 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19827 | 3977 | 3934 | 38 | 98.91c | $+7.00 | $+0.02 | needs ~828 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12649 | 1507 | 1479 | 4 | 99.70c | $-11.57 | $-0.08 | needs ~2655 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19469 | 851 | 838 | 5 | 99.30c | $-1.36 | $-0.02 | needs ~750 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7891 | 7847 | 7803 | 575 | 92.76c | $-437.31 | $-0.60 | needs ~1058 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16155 | 1124 | 1064 | 4 | 99.69c | $-96.34 | $-0.09 | needs ~1717 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12853 | 199 | 188 | 0 | 99.82c | $+30.60 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16155 | 535 | 479 | 5 | 99.26c | $-139.35 | $-0.28 | needs ~749 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19827 | 3977 | 3822 | 38 | 98.93c | $+75.94 | $+0.02 | needs ~742 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12649 | 1507 | 1442 | 4 | 99.71c | $-6.06 | $-0.00 | needs ~1456 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19469 | 851 | 820 | 5 | 99.32c | $+35.33 | $+0.04 | needs ~587 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7891 | 7847 | 7736 | 575 | 92.88c | $-5042.86 | $-0.70 | needs ~1132 more bets with no loss |

