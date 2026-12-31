# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24377 coin-windows from 2026-11-10T10:30 to 2026-12-31T00:15 UTC (2975 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **359 of 24377** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16637 | 1142 | 1114 | 4 | 99.69c | $-17.34 | $-0.16 | needs ~2793 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13225 | 201 | 198 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2700 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16637 | 549 | 538 | 5 | 99.26c | $-11.83 | $-0.22 | needs ~767 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20429 | 4058 | 4015 | 40 | 98.90c | $-3.81 | $-0.01 | needs ~956 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13014 | 1534 | 1506 | 4 | 99.70c | $-11.38 | $-0.08 | needs ~2676 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20058 | 864 | 850 | 6 | 99.30c | $-10.10 | $-0.12 | needs ~934 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8090 | 8044 | 8000 | 591 | 92.77c | $-472.56 | $-0.63 | needs ~1118 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16637 | 1142 | 1081 | 4 | 99.70c | $-93.85 | $-0.09 | needs ~1721 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13225 | 201 | 190 | 0 | 99.82c | $+30.87 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16637 | 549 | 491 | 5 | 99.26c | $-132.92 | $-0.26 | needs ~745 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20429 | 4058 | 3897 | 40 | 98.93c | $-30.86 | $-0.01 | needs ~860 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13014 | 1534 | 1467 | 4 | 99.71c | $-2.08 | $-0.00 | needs ~1452 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20058 | 864 | 831 | 6 | 99.31c | $-51.34 | $-0.06 | needs ~752 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8090 | 8044 | 7929 | 591 | 92.89c | $-5413.09 | $-0.73 | needs ~1193 more bets with no loss |

