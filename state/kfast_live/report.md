# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16826 coin-windows from 2026-11-10T10:30 to 2026-12-17T23:00 UTC (2136 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **240 of 16826** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11682 | 779 | 755 | 4 | 99.68c | $-23.78 | $-0.31 | needs ~2950 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9408 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11682 | 392 | 382 | 5 | 99.25c | $-22.46 | $-0.59 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14215 | 2961 | 2927 | 30 | 98.87c | $-1.69 | $-0.01 | needs ~805 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9244 | 1039 | 1015 | 3 | 99.71c | $-11.72 | $-0.12 | needs ~2676 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13972 | 591 | 580 | 4 | 99.12c | $+4.18 | $+0.07 | needs ~461 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5559 | 5529 | 5492 | 399 | 92.67c | $-204.97 | $-0.40 | needs ~642 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11682 | 779 | 732 | 4 | 99.68c | $-184.34 | $-0.25 | needs ~1974 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9408 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11682 | 392 | 347 | 5 | 99.25c | $-236.78 | $-0.66 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14215 | 2961 | 2844 | 30 | 98.90c | $-30.84 | $-0.01 | needs ~760 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9244 | 1039 | 982 | 3 | 99.72c | $-43.09 | $-0.04 | needs ~1557 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13972 | 591 | 563 | 4 | 99.14c | $+70.96 | $+0.12 | needs ~381 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5559 | 5529 | 5444 | 399 | 92.81c | $-2644.30 | $-0.52 | needs ~711 more bets with no loss |

