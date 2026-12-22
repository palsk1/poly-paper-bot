# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18869 coin-windows from 2026-11-10T10:30 to 2026-12-22T09:30 UTC (2363 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **268 of 18869** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13047 | 879 | 853 | 4 | 99.69c | $-22.50 | $-0.26 | needs ~3025 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10459 | 148 | 145 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2304 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13047 | 438 | 428 | 5 | 99.27c | $-19.97 | $-0.47 | needs ~895 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15914 | 3255 | 3217 | 32 | 98.90c | $-0.68 | $-0.00 | needs ~837 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10281 | 1157 | 1132 | 3 | 99.71c | $-9.27 | $-0.08 | needs ~2495 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15636 | 656 | 643 | 5 | 99.18c | $-5.05 | $-0.08 | needs ~675 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6220 | 6186 | 6146 | 461 | 92.65c | $-361.32 | $-0.63 | needs ~891 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13047 | 879 | 824 | 4 | 99.69c | $-164.32 | $-0.20 | needs ~1962 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10459 | 148 | 140 | 0 | 99.81c | $+24.48 | $+0.17 | needs ~1181 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13047 | 438 | 391 | 5 | 99.27c | $-211.85 | $-0.52 | needs ~872 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15914 | 3255 | 3124 | 32 | 98.93c | $-15.82 | $-0.01 | needs ~781 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10281 | 1157 | 1096 | 3 | 99.72c | $-10.52 | $-0.01 | needs ~1413 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15636 | 656 | 625 | 5 | 99.20c | $-16.39 | $-0.03 | needs ~562 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6220 | 6186 | 6088 | 461 | 92.78c | $-4239.38 | $-0.74 | needs ~961 more bets with no loss |

