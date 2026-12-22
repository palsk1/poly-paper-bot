# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19067 coin-windows from 2026-11-10T10:30 to 2026-12-22T16:15 UTC (2385 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **269 of 19067** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 222 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13167 | 883 | 857 | 4 | 99.69c | $-22.49 | $-0.26 | needs ~3038 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10545 | 148 | 145 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2304 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13167 | 440 | 430 | 5 | 99.27c | $-19.87 | $-0.46 | needs ~895 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16081 | 3284 | 3245 | 33 | 98.89c | $-6.78 | $-0.02 | needs ~906 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10368 | 1166 | 1141 | 3 | 99.71c | $-9.23 | $-0.08 | needs ~2508 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15795 | 660 | 647 | 5 | 99.19c | $-5.02 | $-0.08 | needs ~678 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6282 | 6248 | 6208 | 465 | 92.65c | $-357.61 | $-0.62 | needs ~887 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13167 | 883 | 828 | 4 | 99.69c | $-163.87 | $-0.20 | needs ~1967 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10545 | 148 | 140 | 0 | 99.81c | $+24.48 | $+0.17 | needs ~1181 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13167 | 440 | 393 | 5 | 99.27c | $-210.85 | $-0.52 | needs ~872 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16081 | 3284 | 3152 | 33 | 98.93c | $-76.43 | $-0.02 | needs ~848 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10368 | 1166 | 1105 | 3 | 99.72c | $-9.35 | $-0.01 | needs ~1414 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15795 | 660 | 629 | 5 | 99.20c | $-15.76 | $-0.02 | needs ~564 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6282 | 6248 | 6150 | 465 | 92.78c | $-4202.28 | $-0.73 | needs ~957 more bets with no loss |

