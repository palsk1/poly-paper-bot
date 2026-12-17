# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16277 coin-windows from 2026-11-10T10:30 to 2026-12-17T01:00 UTC (2075 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **232 of 16277** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11344 | 768 | 744 | 4 | 99.68c | $-23.93 | $-0.32 | needs ~2941 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9156 | 135 | 132 | 0 | 99.80c | $+1.33 | $+0.10 | needs ~2149 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11344 | 388 | 378 | 5 | 99.25c | $-22.68 | $-0.60 | needs ~908 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13766 | 2881 | 2848 | 29 | 98.87c | $+1.56 | $+0.01 | needs ~759 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9000 | 1019 | 995 | 3 | 99.72c | $-12.41 | $-0.12 | needs ~2766 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13541 | 581 | 570 | 4 | 99.11c | $+3.87 | $+0.07 | needs ~461 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5375 | 5347 | 5312 | 387 | 92.69c | $-218.23 | $-0.44 | needs ~659 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11344 | 768 | 722 | 4 | 99.68c | $-186.67 | $-0.26 | needs ~1975 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9156 | 135 | 128 | 0 | 99.80c | $+23.12 | $+0.18 | needs ~1151 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11344 | 388 | 343 | 5 | 99.25c | $-239.07 | $-0.67 | needs ~884 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13766 | 2881 | 2769 | 29 | 98.90c | $+0.79 | $+0.00 | needs ~717 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9000 | 1019 | 968 | 3 | 99.72c | $-51.03 | $-0.05 | needs ~1613 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13541 | 581 | 553 | 4 | 99.13c | $+67.23 | $+0.12 | needs ~381 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5375 | 5347 | 5266 | 387 | 92.83c | $-2760.75 | $-0.56 | needs ~727 more bets with no loss |

