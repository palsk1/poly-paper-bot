# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24215 coin-windows from 2026-11-10T10:30 to 2026-12-30T19:45 UTC (2957 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **355 of 24215** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16524 | 1136 | 1108 | 4 | 99.69c | $-17.37 | $-0.16 | needs ~2783 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13139 | 200 | 197 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2686 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16524 | 544 | 533 | 5 | 99.26c | $-12.08 | $-0.23 | needs ~769 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20290 | 4038 | 3995 | 40 | 98.90c | $-4.91 | $-0.01 | needs ~965 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12929 | 1527 | 1499 | 4 | 99.70c | $-11.41 | $-0.08 | needs ~2668 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19922 | 863 | 849 | 6 | 99.30c | $-10.11 | $-0.12 | needs ~934 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8043 | 7998 | 7954 | 588 | 92.77c | $-473.39 | $-0.64 | needs ~1118 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16524 | 1136 | 1075 | 4 | 99.70c | $-94.61 | $-0.09 | needs ~1718 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13139 | 200 | 189 | 0 | 99.82c | $+30.78 | $+0.16 | needs ~1236 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16524 | 544 | 486 | 5 | 99.26c | $-135.42 | $-0.27 | needs ~746 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20290 | 4038 | 3878 | 40 | 98.93c | $-42.25 | $-0.01 | needs ~871 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12929 | 1527 | 1460 | 4 | 99.71c | $-2.98 | $-0.00 | needs ~1452 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19922 | 863 | 830 | 6 | 99.31c | $-51.52 | $-0.06 | needs ~751 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8043 | 7998 | 7884 | 588 | 92.89c | $-5414.12 | $-0.73 | needs ~1192 more bets with no loss |

