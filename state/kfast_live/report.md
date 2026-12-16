# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16232 coin-windows from 2026-11-10T10:30 to 2026-12-16T23:45 UTC (2070 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **232 of 16232** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11312 | 766 | 742 | 4 | 99.68c | $-23.93 | $-0.32 | needs ~2933 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9129 | 134 | 131 | 0 | 99.80c | $+1.33 | $+0.10 | needs ~2132 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11312 | 385 | 375 | 5 | 99.25c | $-22.83 | $-0.61 | needs ~908 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13727 | 2873 | 2840 | 29 | 98.86c | $+1.36 | $+0.00 | needs ~759 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8975 | 1016 | 992 | 3 | 99.72c | $-12.47 | $-0.13 | needs ~2770 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13502 | 581 | 570 | 4 | 99.11c | $+3.87 | $+0.07 | needs ~461 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5361 | 5333 | 5298 | 386 | 92.68c | $-213.04 | $-0.43 | needs ~650 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11312 | 766 | 721 | 4 | 99.68c | $-186.76 | $-0.26 | needs ~1974 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9129 | 134 | 128 | 0 | 99.80c | $+23.12 | $+0.18 | needs ~1151 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11312 | 385 | 341 | 5 | 99.25c | $-240.22 | $-0.68 | needs ~884 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13727 | 2873 | 2762 | 29 | 98.90c | $-1.13 | $-0.00 | needs ~718 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8975 | 1016 | 965 | 3 | 99.72c | $-51.72 | $-0.05 | needs ~1615 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13502 | 581 | 553 | 4 | 99.13c | $+67.23 | $+0.12 | needs ~381 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5361 | 5333 | 5253 | 386 | 92.82c | $-2709.30 | $-0.55 | needs ~719 more bets with no loss |

