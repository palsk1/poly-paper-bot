# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16583 coin-windows from 2026-11-10T10:30 to 2026-12-17T13:30 UTC (2109 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **239 of 16583** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11523 | 774 | 750 | 4 | 99.68c | $-23.84 | $-0.32 | needs ~2944 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9289 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11523 | 390 | 380 | 5 | 99.25c | $-22.56 | $-0.59 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14015 | 2931 | 2897 | 30 | 98.88c | $-5.89 | $-0.02 | needs ~850 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9125 | 1033 | 1009 | 3 | 99.71c | $-11.74 | $-0.12 | needs ~2664 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13774 | 586 | 575 | 4 | 99.12c | $+3.89 | $+0.07 | needs ~464 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5484 | 5454 | 5417 | 394 | 92.69c | $-213.68 | $-0.42 | needs ~654 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11523 | 774 | 727 | 4 | 99.68c | $-185.34 | $-0.25 | needs ~1973 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9289 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11523 | 390 | 345 | 5 | 99.25c | $-237.83 | $-0.67 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14015 | 2931 | 2816 | 30 | 98.91c | $-73.13 | $-0.03 | needs ~805 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9125 | 1033 | 979 | 3 | 99.72c | $-43.69 | $-0.04 | needs ~1556 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13774 | 586 | 558 | 4 | 99.13c | $+67.86 | $+0.12 | needs ~384 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5484 | 5454 | 5369 | 394 | 92.82c | $-2724.29 | $-0.54 | needs ~722 more bets with no loss |

