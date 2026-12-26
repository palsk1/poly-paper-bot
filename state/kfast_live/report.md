# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21272 coin-windows from 2026-11-10T10:30 to 2026-12-26T05:15 UTC (2630 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **302 of 21272** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14645 | 980 | 953 | 4 | 99.70c | $-21.41 | $-0.22 | needs ~3125 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11707 | 164 | 161 | 0 | 99.81c | $+1.45 | $+0.09 | needs ~2390 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14645 | 478 | 467 | 5 | 99.28c | $-17.71 | $-0.38 | needs ~874 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17912 | 3613 | 3570 | 35 | 98.91c | $+1.62 | $+0.00 | needs ~850 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11528 | 1312 | 1285 | 4 | 99.69c | $-13.89 | $-0.11 | needs ~2626 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17586 | 742 | 729 | 5 | 99.25c | $-4.10 | $-0.06 | needs ~735 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7016 | 6979 | 6938 | 509 | 92.68c | $-311.81 | $-0.48 | needs ~841 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14645 | 980 | 923 | 4 | 99.71c | $-146.17 | $-0.16 | needs ~1972 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11707 | 164 | 155 | 0 | 99.81c | $+26.57 | $+0.17 | needs ~1197 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14645 | 478 | 427 | 5 | 99.28c | $-190.41 | $-0.43 | needs ~854 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17912 | 3613 | 3468 | 35 | 98.93c | $+14.90 | $+0.00 | needs ~779 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11528 | 1312 | 1248 | 4 | 99.70c | $-44.66 | $-0.04 | needs ~1537 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17586 | 742 | 711 | 5 | 99.27c | $-0.15 | $-0.00 | needs ~596 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7016 | 6979 | 6879 | 509 | 92.80c | $-3755.61 | $-0.58 | needs ~911 more bets with no loss |

