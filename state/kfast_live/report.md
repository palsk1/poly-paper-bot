# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21920 coin-windows from 2026-11-10T10:30 to 2026-12-27T04:00 UTC (2702 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **320 of 21920** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15047 | 1041 | 1013 | 4 | 99.68c | $-18.73 | $-0.18 | needs ~2773 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12005 | 181 | 178 | 0 | 99.81c | $+1.50 | $+0.08 | needs ~2548 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15047 | 501 | 490 | 5 | 99.25c | $-14.48 | $-0.30 | needs ~788 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18428 | 3732 | 3689 | 36 | 98.90c | $+4.51 | $+0.01 | needs ~829 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11816 | 1396 | 1368 | 4 | 99.69c | $-12.80 | $-0.09 | needs ~2628 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18092 | 786 | 773 | 5 | 99.26c | $-2.03 | $-0.03 | needs ~712 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7284 | 7245 | 7203 | 522 | 92.74c | $-304.25 | $-0.45 | needs ~842 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15047 | 1041 | 983 | 4 | 99.69c | $-114.82 | $-0.12 | needs ~1755 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12005 | 181 | 172 | 0 | 99.82c | $+28.55 | $+0.16 | needs ~1223 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15047 | 501 | 448 | 5 | 99.25c | $-158.63 | $-0.34 | needs ~767 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18428 | 3732 | 3585 | 36 | 98.93c | $+47.30 | $+0.01 | needs ~753 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11816 | 1396 | 1331 | 4 | 99.70c | $-27.06 | $-0.02 | needs ~1496 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18092 | 786 | 755 | 5 | 99.28c | $+23.71 | $+0.03 | needs ~569 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7284 | 7245 | 7142 | 522 | 92.87c | $-3687.11 | $-0.55 | needs ~913 more bets with no loss |

