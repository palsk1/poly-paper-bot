# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 13001 coin-windows from 2026-11-10T10:30 to 2026-12-07T13:15 UTC (1711 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **187 of 13001** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9195 | 648 | 628 | 2 | 99.66c | $-5.35 | $-0.09 | needs ~1639 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7460 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9195 | 337 | 327 | 3 | 99.23c | $-5.71 | $-0.17 | needs ~573 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11087 | 2387 | 2361 | 24 | 98.90c | $-5.69 | $-0.02 | needs ~800 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7351 | 879 | 860 | 3 | 99.72c | $-14.75 | $-0.17 | needs ~2893 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10906 | 482 | 473 | 3 | 99.08c | $+7.68 | $+0.16 | needs ~357 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4240 | 4215 | 4187 | 295 | 92.84c | $-134.67 | $-0.34 | needs ~510 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9195 | 648 | 611 | 2 | 99.67c | $-9.13 | $-0.01 | needs ~1078 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7460 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9195 | 337 | 298 | 3 | 99.23c | $-67.59 | $-0.22 | needs ~553 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11087 | 2387 | 2304 | 24 | 98.93c | $-68.52 | $-0.03 | needs ~770 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7351 | 879 | 837 | 3 | 99.72c | $-84.15 | $-0.10 | needs ~1747 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10906 | 482 | 458 | 3 | 99.10c | $+101.19 | $+0.22 | needs ~295 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4240 | 4215 | 4154 | 295 | 92.99c | $-1789.41 | $-0.46 | needs ~567 more bets with no loss |

