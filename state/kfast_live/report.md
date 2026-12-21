# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18212 coin-windows from 2026-11-10T10:30 to 2026-12-21T07:45 UTC (2290 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **258 of 18212** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12594 | 852 | 827 | 4 | 99.69c | $-22.99 | $-0.28 | needs ~3043 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10108 | 145 | 142 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2274 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12594 | 425 | 415 | 5 | 99.27c | $-20.75 | $-0.50 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15366 | 3170 | 3132 | 31 | 98.89c | $+2.52 | $+0.01 | needs ~789 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9932 | 1116 | 1091 | 3 | 99.71c | $-10.43 | $-0.10 | needs ~2612 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15102 | 640 | 628 | 4 | 99.17c | $+4.82 | $+0.08 | needs ~483 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6021 | 5989 | 5950 | 441 | 92.66c | $-303.42 | $-0.55 | needs ~801 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12594 | 852 | 799 | 4 | 99.69c | $-171.17 | $-0.21 | needs ~1983 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10108 | 145 | 137 | 0 | 99.81c | $+24.12 | $+0.17 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12594 | 425 | 380 | 5 | 99.27c | $-219.43 | $-0.56 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15366 | 3170 | 3044 | 31 | 98.92c | $+14.89 | $+0.00 | needs ~737 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9932 | 1116 | 1055 | 3 | 99.72c | $-25.22 | $-0.02 | needs ~1492 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15102 | 640 | 610 | 4 | 99.18c | $+80.99 | $+0.13 | needs ~391 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6021 | 5989 | 5895 | 441 | 92.79c | $-3652.10 | $-0.66 | needs ~870 more bets with no loss |

