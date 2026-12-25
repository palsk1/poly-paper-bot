# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21119 coin-windows from 2026-11-10T10:30 to 2026-12-25T22:30 UTC (2613 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **297 of 21119** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14533 | 973 | 946 | 4 | 99.70c | $-21.44 | $-0.23 | needs ~3109 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11611 | 164 | 161 | 0 | 99.81c | $+1.45 | $+0.09 | needs ~2390 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14533 | 474 | 463 | 5 | 99.28c | $-17.91 | $-0.39 | needs ~875 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17781 | 3595 | 3552 | 35 | 98.90c | $+0.46 | $+0.00 | needs ~860 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11432 | 1292 | 1264 | 4 | 99.69c | $-14.13 | $-0.11 | needs ~2618 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17455 | 733 | 720 | 5 | 99.25c | $-4.18 | $-0.06 | needs ~728 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6974 | 6937 | 6896 | 507 | 92.68c | $-319.69 | $-0.50 | needs ~851 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14533 | 973 | 916 | 4 | 99.70c | $-147.06 | $-0.16 | needs ~1968 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11611 | 164 | 155 | 0 | 99.81c | $+26.57 | $+0.17 | needs ~1197 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14533 | 474 | 424 | 5 | 99.28c | $-192.21 | $-0.44 | needs ~855 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17781 | 3595 | 3450 | 35 | 98.93c | $+2.54 | $+0.00 | needs ~790 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11432 | 1292 | 1228 | 4 | 99.69c | $-48.54 | $-0.04 | needs ~1541 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17455 | 733 | 702 | 5 | 99.26c | $-1.61 | $-0.00 | needs ~592 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6974 | 6937 | 6837 | 507 | 92.80c | $-3833.16 | $-0.60 | needs ~922 more bets with no loss |

