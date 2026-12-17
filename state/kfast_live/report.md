# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16448 coin-windows from 2026-11-10T10:30 to 2026-12-17T07:45 UTC (2094 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **238 of 16448** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11447 | 770 | 746 | 4 | 99.68c | $-23.85 | $-0.32 | needs ~2931 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9235 | 136 | 133 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2147 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11447 | 390 | 380 | 5 | 99.25c | $-22.56 | $-0.59 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13906 | 2906 | 2872 | 29 | 98.87c | $+2.77 | $+0.01 | needs ~750 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9076 | 1027 | 1003 | 3 | 99.71c | $-11.95 | $-0.12 | needs ~2690 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13673 | 583 | 572 | 4 | 99.11c | $+3.88 | $+0.07 | needs ~462 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5433 | 5405 | 5369 | 392 | 92.67c | $-219.66 | $-0.44 | needs ~661 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11447 | 770 | 724 | 4 | 99.68c | $-185.75 | $-0.25 | needs ~1969 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9235 | 136 | 129 | 0 | 99.80c | $+23.30 | $+0.18 | needs ~1150 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11447 | 390 | 345 | 5 | 99.25c | $-237.83 | $-0.67 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13906 | 2906 | 2793 | 29 | 98.90c | $+13.36 | $+0.00 | needs ~707 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9076 | 1027 | 975 | 3 | 99.72c | $-46.12 | $-0.05 | needs ~1573 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13673 | 583 | 555 | 4 | 99.13c | $+67.50 | $+0.12 | needs ~382 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5433 | 5405 | 5323 | 392 | 92.81c | $-2777.30 | $-0.56 | needs ~729 more bets with no loss |

