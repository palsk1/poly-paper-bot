# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21092 coin-windows from 2026-11-10T10:30 to 2026-12-25T21:45 UTC (2610 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **297 of 21092** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14510 | 969 | 942 | 4 | 99.70c | $-21.44 | $-0.23 | needs ~3096 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11592 | 160 | 157 | 0 | 99.81c | $+1.45 | $+0.09 | needs ~2330 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14510 | 474 | 463 | 5 | 99.28c | $-17.91 | $-0.39 | needs ~875 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17757 | 3590 | 3547 | 35 | 98.90c | $+0.24 | $+0.00 | needs ~862 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11414 | 1287 | 1260 | 4 | 99.69c | $-14.15 | $-0.11 | needs ~2613 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17432 | 733 | 720 | 5 | 99.25c | $-4.18 | $-0.06 | needs ~728 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6966 | 6929 | 6888 | 506 | 92.67c | $-313.73 | $-0.49 | needs ~842 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14510 | 969 | 912 | 4 | 99.70c | $-147.42 | $-0.16 | needs ~1963 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11592 | 160 | 151 | 0 | 99.81c | $+26.21 | $+0.17 | needs ~1184 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14510 | 474 | 424 | 5 | 99.28c | $-192.21 | $-0.44 | needs ~855 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17757 | 3590 | 3445 | 35 | 98.93c | $+0.53 | $+0.00 | needs ~791 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11414 | 1287 | 1224 | 4 | 99.69c | $-49.16 | $-0.04 | needs ~1542 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17432 | 733 | 702 | 5 | 99.26c | $-1.61 | $-0.00 | needs ~592 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6966 | 6929 | 6829 | 506 | 92.80c | $-3772.36 | $-0.59 | needs ~912 more bets with no loss |

