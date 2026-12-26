# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21740 coin-windows from 2026-11-10T10:30 to 2026-12-26T20:30 UTC (2682 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **316 of 21740** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14921 | 1023 | 995 | 4 | 99.70c | $-20.53 | $-0.21 | needs ~3069 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11912 | 180 | 177 | 0 | 99.81c | $+1.49 | $+0.08 | needs ~2552 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14921 | 488 | 477 | 5 | 99.28c | $-16.67 | $-0.35 | needs ~850 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18273 | 3690 | 3647 | 36 | 98.91c | $-0.81 | $-0.00 | needs ~886 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11726 | 1374 | 1347 | 4 | 99.69c | $-13.17 | $-0.10 | needs ~2643 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17943 | 771 | 758 | 5 | 99.26c | $-2.63 | $-0.03 | needs ~717 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7217 | 7179 | 7137 | 520 | 92.73c | $-318.06 | $-0.48 | needs ~859 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14921 | 1023 | 965 | 4 | 99.70c | $-134.05 | $-0.14 | needs ~1921 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11912 | 180 | 171 | 0 | 99.82c | $+28.37 | $+0.16 | needs ~1224 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14921 | 488 | 436 | 5 | 99.27c | $-180.27 | $-0.40 | needs ~829 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18273 | 3690 | 3542 | 36 | 98.93c | $-7.00 | $-0.00 | needs ~810 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11726 | 1374 | 1310 | 4 | 99.70c | $-32.47 | $-0.02 | needs ~1515 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17943 | 771 | 740 | 5 | 99.27c | $+16.61 | $+0.02 | needs ~576 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7217 | 7179 | 7078 | 520 | 92.85c | $-3823.01 | $-0.58 | needs ~931 more bets with no loss |

