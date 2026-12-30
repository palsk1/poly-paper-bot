# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24350 coin-windows from 2026-11-10T10:30 to 2026-12-30T23:30 UTC (2972 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **358 of 24350** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16619 | 1142 | 1114 | 4 | 99.69c | $-17.34 | $-0.16 | needs ~2793 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13210 | 201 | 198 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2700 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16619 | 549 | 538 | 5 | 99.26c | $-11.83 | $-0.22 | needs ~767 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20408 | 4057 | 4014 | 40 | 98.90c | $-3.83 | $-0.01 | needs ~956 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13001 | 1532 | 1504 | 4 | 99.70c | $-11.39 | $-0.08 | needs ~2674 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20037 | 864 | 850 | 6 | 99.30c | $-10.10 | $-0.12 | needs ~934 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8083 | 8037 | 7993 | 590 | 92.77c | $-467.85 | $-0.63 | needs ~1111 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16619 | 1142 | 1081 | 4 | 99.70c | $-93.85 | $-0.09 | needs ~1721 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13210 | 201 | 190 | 0 | 99.82c | $+30.87 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16619 | 549 | 491 | 5 | 99.26c | $-132.92 | $-0.26 | needs ~745 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20408 | 4057 | 3896 | 40 | 98.93c | $-31.13 | $-0.01 | needs ~861 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13001 | 1532 | 1465 | 4 | 99.71c | $-2.35 | $-0.00 | needs ~1452 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20037 | 864 | 831 | 6 | 99.31c | $-51.34 | $-0.06 | needs ~752 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8083 | 8037 | 7922 | 590 | 92.89c | $-5365.46 | $-0.72 | needs ~1186 more bets with no loss |

