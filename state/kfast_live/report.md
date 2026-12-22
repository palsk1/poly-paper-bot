# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19139 coin-windows from 2026-11-10T10:30 to 2026-12-22T19:15 UTC (2393 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **271 of 19139** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 222 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13208 | 884 | 858 | 4 | 99.69c | $-22.49 | $-0.26 | needs ~3041 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10581 | 149 | 146 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2320 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13208 | 440 | 430 | 5 | 99.27c | $-19.87 | $-0.46 | needs ~895 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16131 | 3290 | 3251 | 33 | 98.90c | $-6.37 | $-0.02 | needs ~902 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10402 | 1170 | 1145 | 3 | 99.71c | $-9.21 | $-0.08 | needs ~2513 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15848 | 664 | 651 | 5 | 99.19c | $-4.99 | $-0.08 | needs ~681 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6310 | 6276 | 6236 | 468 | 92.64c | $-363.73 | $-0.63 | needs ~896 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13208 | 884 | 829 | 4 | 99.70c | $-163.78 | $-0.19 | needs ~1968 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10581 | 149 | 141 | 0 | 99.81c | $+24.57 | $+0.17 | needs ~1184 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13208 | 440 | 393 | 5 | 99.27c | $-210.85 | $-0.52 | needs ~872 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16131 | 3290 | 3158 | 33 | 98.93c | $-72.36 | $-0.02 | needs ~844 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10402 | 1170 | 1109 | 3 | 99.72c | $-8.81 | $-0.01 | needs ~1415 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15848 | 664 | 633 | 5 | 99.21c | $-15.13 | $-0.02 | needs ~566 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6310 | 6276 | 6178 | 468 | 92.77c | $-4263.55 | $-0.74 | needs ~966 more bets with no loss |

