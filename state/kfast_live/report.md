# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 13334 coin-windows from 2026-11-10T10:30 to 2026-12-08T07:15 UTC (1748 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **191 of 13334** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9414 | 657 | 637 | 2 | 99.66c | $-5.23 | $-0.08 | needs ~1644 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7637 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9414 | 341 | 331 | 3 | 99.24c | $-5.49 | $-0.17 | needs ~572 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11357 | 2428 | 2402 | 24 | 98.90c | $-1.71 | $-0.01 | needs ~760 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7519 | 885 | 866 | 3 | 99.72c | $-14.73 | $-0.17 | needs ~2908 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11178 | 490 | 481 | 3 | 99.10c | $+7.76 | $+0.16 | needs ~361 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4354 | 4329 | 4301 | 306 | 92.77c | $-136.90 | $-0.34 | needs ~513 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9414 | 657 | 619 | 2 | 99.67c | $-7.56 | $-0.01 | needs ~1079 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7637 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9414 | 341 | 301 | 3 | 99.23c | $-65.74 | $-0.21 | needs ~552 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11357 | 2428 | 2344 | 24 | 98.93c | $-30.57 | $-0.01 | needs ~732 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7519 | 885 | 843 | 3 | 99.72c | $-83.43 | $-0.10 | needs ~1751 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11178 | 490 | 466 | 3 | 99.11c | $+102.56 | $+0.22 | needs ~297 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4354 | 4329 | 4267 | 306 | 92.91c | $-1827.60 | $-0.46 | needs ~572 more bets with no loss |

