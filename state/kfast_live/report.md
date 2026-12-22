# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18932 coin-windows from 2026-11-10T10:30 to 2026-12-22T12:30 UTC (2370 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **268 of 18932** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 222 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13087 | 881 | 855 | 4 | 99.69c | $-22.49 | $-0.26 | needs ~3030 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10484 | 148 | 145 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2304 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13087 | 439 | 429 | 5 | 99.27c | $-19.92 | $-0.46 | needs ~895 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15972 | 3269 | 3230 | 32 | 98.90c | $+1.52 | $+0.00 | needs ~812 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10306 | 1159 | 1134 | 3 | 99.71c | $-9.26 | $-0.08 | needs ~2497 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15689 | 657 | 644 | 5 | 99.18c | $-5.03 | $-0.08 | needs ~675 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6239 | 6205 | 6165 | 462 | 92.65c | $-359.47 | $-0.63 | needs ~889 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13087 | 881 | 826 | 4 | 99.69c | $-164.05 | $-0.20 | needs ~1964 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10484 | 148 | 140 | 0 | 99.81c | $+24.48 | $+0.17 | needs ~1181 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13087 | 439 | 392 | 5 | 99.27c | $-211.35 | $-0.52 | needs ~872 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15972 | 3269 | 3137 | 32 | 98.93c | $+6.43 | $+0.00 | needs ~755 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10306 | 1159 | 1098 | 3 | 99.72c | $-10.25 | $-0.01 | needs ~1413 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15689 | 657 | 626 | 5 | 99.20c | $-16.12 | $-0.03 | needs ~562 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6239 | 6205 | 6107 | 462 | 92.78c | $-4221.20 | $-0.74 | needs ~959 more bets with no loss |

