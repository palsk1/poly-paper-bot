# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21605 coin-windows from 2026-11-10T10:30 to 2026-12-26T16:45 UTC (2667 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **314 of 21605** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14825 | 1008 | 980 | 4 | 99.70c | $-20.69 | $-0.21 | needs ~3056 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11839 | 175 | 172 | 0 | 99.81c | $+1.46 | $+0.09 | needs ~2534 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14825 | 483 | 472 | 5 | 99.27c | $-16.92 | $-0.36 | needs ~851 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18159 | 3670 | 3627 | 36 | 98.91c | $-2.94 | $-0.01 | needs ~908 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11652 | 1351 | 1324 | 4 | 99.69c | $-13.70 | $-0.10 | needs ~2677 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17831 | 766 | 753 | 5 | 99.26c | $-3.36 | $-0.04 | needs ~735 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7176 | 7138 | 7096 | 516 | 92.71c | $-296.13 | $-0.45 | needs ~824 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14825 | 1008 | 950 | 4 | 99.70c | $-136.79 | $-0.14 | needs ~1921 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11839 | 175 | 166 | 0 | 99.82c | $+27.65 | $+0.16 | needs ~1224 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14825 | 483 | 432 | 5 | 99.27c | $-182.55 | $-0.41 | needs ~831 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18159 | 3670 | 3524 | 36 | 98.94c | $-28.96 | $-0.01 | needs ~833 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11652 | 1351 | 1287 | 4 | 99.70c | $-39.47 | $-0.03 | needs ~1544 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17831 | 766 | 735 | 5 | 99.28c | $+9.03 | $+0.01 | needs ~592 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7176 | 7138 | 7037 | 516 | 92.84c | $-3601.66 | $-0.55 | needs ~895 more bets with no loss |

