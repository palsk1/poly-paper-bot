# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21785 coin-windows from 2026-11-10T10:30 to 2026-12-26T23:45 UTC (2687 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **315 of 21785** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14953 | 1027 | 999 | 4 | 99.70c | $-20.52 | $-0.21 | needs ~3080 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11936 | 178 | 175 | 0 | 99.81c | $+1.48 | $+0.08 | needs ~2541 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14953 | 491 | 480 | 5 | 99.28c | $-16.52 | $-0.34 | needs ~849 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18312 | 3699 | 3656 | 36 | 98.91c | $-1.33 | $-0.00 | needs ~895 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11751 | 1381 | 1353 | 4 | 99.69c | $-13.14 | $-0.10 | needs ~2649 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17982 | 772 | 759 | 5 | 99.27c | $-3.24 | $-0.04 | needs ~737 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7236 | 7197 | 7155 | 519 | 92.72c | $-294.24 | $-0.44 | needs ~824 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14953 | 1027 | 969 | 4 | 99.71c | $-133.60 | $-0.14 | needs ~1924 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11936 | 178 | 169 | 0 | 99.82c | $+28.10 | $+0.16 | needs ~1223 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14953 | 491 | 439 | 5 | 99.28c | $-178.77 | $-0.39 | needs ~829 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18312 | 3699 | 3552 | 36 | 98.94c | $-12.03 | $-0.00 | needs ~819 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11751 | 1381 | 1316 | 4 | 99.70c | $-31.48 | $-0.02 | needs ~1514 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17982 | 772 | 741 | 5 | 99.28c | $+10.61 | $+0.01 | needs ~592 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7236 | 7197 | 7094 | 519 | 92.85c | $-3584.19 | $-0.54 | needs ~894 more bets with no loss |

