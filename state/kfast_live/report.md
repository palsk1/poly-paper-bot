# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11876 coin-windows from 2026-11-10T10:30 to 2026-12-05T19:00 UTC (1586 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **178 of 11876** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8380 | 619 | 600 | 2 | 99.65c | $-5.66 | $-0.09 | needs ~1613 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6809 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8380 | 324 | 314 | 3 | 99.22c | $-6.43 | $-0.20 | needs ~577 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10127 | 2231 | 2206 | 24 | 98.88c | $-17.42 | $-0.08 | needs ~905 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6704 | 829 | 811 | 3 | 99.71c | $-15.08 | $-0.19 | needs ~2807 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9959 | 460 | 451 | 3 | 99.05c | $+7.58 | $+0.17 | needs ~342 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3922 | 3899 | 3874 | 277 | 92.84c | $-165.10 | $-0.46 | needs ~548 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8380 | 619 | 583 | 2 | 99.66c | $-14.47 | $-0.02 | needs ~1077 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6809 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8380 | 324 | 287 | 3 | 99.22c | $-73.97 | $-0.25 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10127 | 2231 | 2155 | 24 | 98.92c | $-185.95 | $-0.09 | needs ~877 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6704 | 829 | 791 | 3 | 99.72c | $-91.23 | $-0.11 | needs ~1731 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9959 | 460 | 438 | 3 | 99.06c | $+98.54 | $+0.22 | needs ~287 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3922 | 3899 | 3843 | 277 | 92.99c | $-2051.57 | $-0.57 | needs ~600 more bets with no loss |

