# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19094 coin-windows from 2026-11-10T10:30 to 2026-12-22T17:00 UTC (2388 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **270 of 19094** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 222 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13184 | 884 | 858 | 4 | 99.69c | $-22.49 | $-0.26 | needs ~3041 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10560 | 149 | 146 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2320 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13184 | 440 | 430 | 5 | 99.27c | $-19.87 | $-0.46 | needs ~895 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16100 | 3285 | 3246 | 33 | 98.90c | $-6.75 | $-0.02 | needs ~906 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10383 | 1169 | 1144 | 3 | 99.71c | $-9.21 | $-0.08 | needs ~2511 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15814 | 660 | 647 | 5 | 99.19c | $-5.02 | $-0.08 | needs ~678 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6291 | 6257 | 6217 | 466 | 92.65c | $-361.06 | $-0.62 | needs ~892 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13184 | 884 | 829 | 4 | 99.70c | $-163.78 | $-0.19 | needs ~1968 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10560 | 149 | 141 | 0 | 99.81c | $+24.57 | $+0.17 | needs ~1184 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13184 | 440 | 393 | 5 | 99.27c | $-210.85 | $-0.52 | needs ~872 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16100 | 3285 | 3153 | 33 | 98.93c | $-76.17 | $-0.02 | needs ~848 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10383 | 1169 | 1108 | 3 | 99.72c | $-8.90 | $-0.01 | needs ~1414 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15814 | 660 | 629 | 5 | 99.20c | $-15.76 | $-0.02 | needs ~564 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6291 | 6257 | 6159 | 466 | 92.78c | $-4236.65 | $-0.73 | needs ~962 more bets with no loss |

