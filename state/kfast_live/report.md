# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16871 coin-windows from 2026-11-10T10:30 to 2026-12-18T00:15 UTC (2141 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **240 of 16871** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11718 | 780 | 756 | 4 | 99.68c | $-23.69 | $-0.31 | needs ~2933 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9443 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11718 | 393 | 383 | 5 | 99.25c | $-22.37 | $-0.58 | needs ~905 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14255 | 2965 | 2931 | 30 | 98.87c | $-1.48 | $-0.01 | needs ~803 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9279 | 1040 | 1016 | 3 | 99.71c | $-11.72 | $-0.12 | needs ~2679 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14012 | 592 | 581 | 4 | 99.12c | $+4.18 | $+0.07 | needs ~462 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5569 | 5539 | 5502 | 400 | 92.67c | $-209.46 | $-0.41 | needs ~650 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11718 | 780 | 733 | 4 | 99.68c | $-183.52 | $-0.25 | needs ~1966 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9443 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11718 | 393 | 348 | 5 | 99.25c | $-235.96 | $-0.65 | needs ~881 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14255 | 2965 | 2848 | 30 | 98.90c | $-28.65 | $-0.01 | needs ~758 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9279 | 1040 | 983 | 3 | 99.72c | $-43.00 | $-0.04 | needs ~1558 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14012 | 592 | 564 | 4 | 99.14c | $+71.05 | $+0.12 | needs ~381 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5569 | 5539 | 5453 | 400 | 92.81c | $-2689.03 | $-0.53 | needs ~718 more bets with no loss |

