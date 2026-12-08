# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 13568 coin-windows from 2026-11-10T10:30 to 2026-12-08T19:15 UTC (1774 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **193 of 13568** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 229 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9563 | 660 | 640 | 2 | 99.66c | $-5.22 | $-0.08 | needs ~1650 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7751 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9563 | 342 | 332 | 3 | 99.24c | $-5.44 | $-0.16 | needs ~571 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11544 | 2456 | 2430 | 24 | 98.91c | $-0.45 | $-0.00 | needs ~753 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7623 | 889 | 870 | 3 | 99.72c | $-14.72 | $-0.17 | needs ~2919 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11362 | 494 | 485 | 3 | 99.10c | $+7.82 | $+0.16 | needs ~363 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4432 | 4407 | 4379 | 313 | 92.75c | $-145.32 | $-0.36 | needs ~528 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9563 | 660 | 622 | 2 | 99.67c | $-7.20 | $-0.01 | needs ~1081 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7751 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9563 | 342 | 302 | 3 | 99.23c | $-65.24 | $-0.21 | needs ~552 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11544 | 2456 | 2370 | 24 | 98.94c | $-17.95 | $-0.01 | needs ~722 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7623 | 889 | 846 | 3 | 99.72c | $-83.06 | $-0.10 | needs ~1752 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11362 | 494 | 470 | 3 | 99.12c | $+103.44 | $+0.22 | needs ~298 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4432 | 4407 | 4343 | 313 | 92.89c | $-1921.68 | $-0.47 | needs ~586 more bets with no loss |

