# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18230 coin-windows from 2026-11-10T10:30 to 2026-12-21T08:15 UTC (2292 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **259 of 18230** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12608 | 854 | 829 | 4 | 99.69c | $-22.97 | $-0.28 | needs ~3045 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10119 | 145 | 142 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2274 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12608 | 425 | 415 | 5 | 99.27c | $-20.75 | $-0.50 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15382 | 3172 | 3134 | 31 | 98.89c | $+2.56 | $+0.01 | needs ~789 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9943 | 1117 | 1092 | 3 | 99.71c | $-10.43 | $-0.10 | needs ~2615 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15118 | 640 | 628 | 4 | 99.17c | $+4.82 | $+0.08 | needs ~483 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6026 | 5994 | 5955 | 443 | 92.66c | $-317.56 | $-0.57 | needs ~821 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12608 | 854 | 801 | 4 | 99.69c | $-170.81 | $-0.21 | needs ~1984 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10119 | 145 | 137 | 0 | 99.81c | $+24.12 | $+0.17 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12608 | 425 | 380 | 5 | 99.27c | $-219.43 | $-0.56 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15382 | 3172 | 3046 | 31 | 98.93c | $+15.43 | $+0.01 | needs ~737 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9943 | 1117 | 1056 | 3 | 99.72c | $-25.13 | $-0.02 | needs ~1492 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15118 | 640 | 610 | 4 | 99.18c | $+80.99 | $+0.13 | needs ~391 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6026 | 5994 | 5900 | 443 | 92.79c | $-3793.37 | $-0.69 | needs ~891 more bets with no loss |

