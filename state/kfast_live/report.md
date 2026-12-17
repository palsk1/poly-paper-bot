# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16493 coin-windows from 2026-11-10T10:30 to 2026-12-17T11:00 UTC (2099 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **238 of 16493** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11475 | 772 | 748 | 4 | 99.68c | $-23.84 | $-0.32 | needs ~2936 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9255 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11475 | 390 | 380 | 5 | 99.25c | $-22.56 | $-0.59 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13945 | 2916 | 2882 | 30 | 98.87c | $-6.49 | $-0.02 | needs ~853 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9093 | 1029 | 1005 | 3 | 99.71c | $-11.78 | $-0.12 | needs ~2661 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13711 | 585 | 574 | 4 | 99.12c | $+3.89 | $+0.07 | needs ~463 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5447 | 5419 | 5383 | 393 | 92.68c | $-223.11 | $-0.44 | needs ~667 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11475 | 772 | 726 | 4 | 99.68c | $-185.48 | $-0.25 | needs ~1971 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9255 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11475 | 390 | 345 | 5 | 99.25c | $-237.83 | $-0.67 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13945 | 2916 | 2802 | 30 | 98.90c | $-79.69 | $-0.03 | needs ~810 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9093 | 1029 | 976 | 3 | 99.72c | $-44.31 | $-0.04 | needs ~1557 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13711 | 585 | 557 | 4 | 99.13c | $+67.77 | $+0.12 | needs ~383 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5447 | 5419 | 5337 | 393 | 92.82c | $-2817.01 | $-0.56 | needs ~736 more bets with no loss |

