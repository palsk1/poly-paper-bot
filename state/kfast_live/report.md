# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20714 coin-windows from 2026-11-10T10:30 to 2026-12-25T09:30 UTC (2568 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **291 of 20714** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14253 | 949 | 922 | 4 | 99.70c | $-21.73 | $-0.24 | needs ~3093 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11398 | 156 | 153 | 0 | 99.81c | $+1.40 | $+0.09 | needs ~2357 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14253 | 466 | 456 | 5 | 99.28c | $-18.34 | $-0.40 | needs ~881 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17436 | 3532 | 3489 | 35 | 98.90c | $-3.18 | $-0.01 | needs ~890 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11214 | 1257 | 1230 | 3 | 99.72c | $-8.48 | $-0.07 | needs ~2566 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17122 | 719 | 706 | 5 | 99.24c | $-4.25 | $-0.06 | needs ~716 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6837 | 6800 | 6759 | 505 | 92.65c | $-376.53 | $-0.60 | needs ~929 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14253 | 949 | 893 | 4 | 99.70c | $-151.78 | $-0.17 | needs ~1971 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11398 | 156 | 148 | 0 | 99.81c | $+25.46 | $+0.17 | needs ~1194 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14253 | 466 | 418 | 5 | 99.28c | $-196.20 | $-0.45 | needs ~860 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17436 | 3532 | 3390 | 35 | 98.93c | $-35.08 | $-0.01 | needs ~823 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11214 | 1257 | 1194 | 3 | 99.72c | $+5.14 | $+0.00 | needs ~1396 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17122 | 719 | 688 | 5 | 99.25c | $-3.46 | $-0.00 | needs ~585 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6837 | 6800 | 6701 | 505 | 92.78c | $-4397.85 | $-0.70 | needs ~1000 more bets with no loss |

