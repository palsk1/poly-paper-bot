# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12263 coin-windows from 2026-11-10T10:30 to 2026-12-06T07:00 UTC (1629 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **181 of 12263** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8652 | 625 | 606 | 2 | 99.65c | $-5.63 | $-0.09 | needs ~1625 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7023 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8652 | 325 | 315 | 3 | 99.23c | $-6.38 | $-0.20 | needs ~577 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10452 | 2287 | 2261 | 24 | 98.89c | $-13.78 | $-0.06 | needs ~875 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6911 | 842 | 824 | 3 | 99.71c | $-15.00 | $-0.18 | needs ~2832 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10280 | 468 | 459 | 3 | 99.06c | $+7.61 | $+0.17 | needs ~347 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4034 | 4011 | 3985 | 285 | 92.83c | $-163.96 | $-0.44 | needs ~549 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8652 | 625 | 589 | 2 | 99.66c | $-13.72 | $-0.02 | needs ~1081 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7023 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8652 | 325 | 288 | 3 | 99.22c | $-73.47 | $-0.25 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10452 | 2287 | 2208 | 24 | 98.93c | $-149.42 | $-0.07 | needs ~846 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6911 | 842 | 802 | 3 | 99.72c | $-89.41 | $-0.11 | needs ~1736 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10280 | 468 | 445 | 3 | 99.08c | $+99.47 | $+0.22 | needs ~289 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4034 | 4011 | 3953 | 285 | 92.97c | $-2053.17 | $-0.55 | needs ~602 more bets with no loss |

