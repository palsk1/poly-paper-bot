# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12371 coin-windows from 2026-11-10T10:30 to 2026-12-06T10:00 UTC (1641 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **182 of 12371** windows. Reading the Kalshi book takes about 142 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8724 | 629 | 610 | 2 | 99.65c | $-5.46 | $-0.09 | needs ~1609 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7076 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8724 | 329 | 319 | 3 | 99.23c | $-6.11 | $-0.19 | needs ~574 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10542 | 2312 | 2286 | 24 | 98.89c | $-10.68 | $-0.05 | needs ~841 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6963 | 848 | 830 | 3 | 99.71c | $-14.93 | $-0.18 | needs ~2836 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10368 | 470 | 461 | 3 | 99.06c | $+7.62 | $+0.17 | needs ~349 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4073 | 4049 | 4023 | 286 | 92.85c | $-155.28 | $-0.41 | needs ~538 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8724 | 629 | 593 | 2 | 99.66c | $-11.78 | $-0.02 | needs ~1071 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7076 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8724 | 329 | 291 | 3 | 99.22c | $-71.15 | $-0.24 | needs ~554 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10542 | 2312 | 2233 | 24 | 98.92c | $-118.99 | $-0.05 | needs ~813 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6963 | 848 | 808 | 3 | 99.72c | $-88.30 | $-0.11 | needs ~1736 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10368 | 470 | 447 | 3 | 99.08c | $+99.74 | $+0.22 | needs ~290 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4073 | 4049 | 3990 | 286 | 92.99c | $-1969.27 | $-0.53 | needs ~591 more bets with no loss |

