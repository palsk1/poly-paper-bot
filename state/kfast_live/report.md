# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10400 coin-windows from 2026-11-10T10:30 to 2026-12-01T13:30 UTC (1422 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **171 of 10400** windows. Reading the Kalshi book takes about 139 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7304 | 577 | 560 | 2 | 99.64c | $-6.10 | $-0.11 | needs ~1573 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5948 | 103 | 101 | 0 | 99.79c | $+1.06 | $+0.10 | needs ~2095 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7304 | 300 | 290 | 3 | 99.21c | $-7.90 | $-0.27 | needs ~588 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8848 | 2018 | 1998 | 24 | 98.84c | $-30.54 | $-0.15 | needs ~999 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5856 | 751 | 734 | 3 | 99.70c | $-15.67 | $-0.21 | needs ~2676 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8704 | 431 | 423 | 3 | 99.04c | $+5.48 | $+0.13 | needs ~365 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3513 | 3492 | 3471 | 243 | 92.87c | $-104.94 | $-0.32 | needs ~444 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7304 | 577 | 545 | 2 | 99.65c | $-22.02 | $-0.04 | needs ~1076 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5948 | 103 | 98 | 0 | 99.80c | $+17.99 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7304 | 300 | 264 | 3 | 99.20c | $-88.21 | $-0.32 | needs ~567 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8848 | 2018 | 1952 | 24 | 98.87c | $-312.93 | $-0.16 | needs ~967 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5856 | 751 | 718 | 3 | 99.70c | $-103.31 | $-0.14 | needs ~1710 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8704 | 431 | 412 | 3 | 99.06c | $+77.66 | $+0.19 | needs ~309 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3513 | 3492 | 3443 | 243 | 93.01c | $-1390.99 | $-0.43 | needs ~489 more bets with no loss |

