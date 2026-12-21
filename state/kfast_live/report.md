# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18140 coin-windows from 2026-11-10T10:30 to 2026-12-21T02:45 UTC (2282 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **254 of 18140** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12561 | 843 | 818 | 4 | 99.69c | $-23.06 | $-0.28 | needs ~3025 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10097 | 142 | 139 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2226 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12561 | 425 | 415 | 5 | 99.27c | $-20.75 | $-0.50 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15311 | 3157 | 3119 | 31 | 98.89c | $+1.79 | $+0.01 | needs ~795 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9919 | 1110 | 1085 | 3 | 99.71c | $-10.51 | $-0.10 | needs ~2613 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15049 | 632 | 620 | 4 | 99.16c | $+4.70 | $+0.08 | needs ~480 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5981 | 5949 | 5910 | 436 | 92.65c | $-272.03 | $-0.49 | needs ~751 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12561 | 843 | 791 | 4 | 99.69c | $-172.56 | $-0.22 | needs ~1980 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10097 | 142 | 134 | 0 | 99.81c | $+23.85 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12561 | 425 | 380 | 5 | 99.27c | $-219.48 | $-0.56 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15311 | 3157 | 3031 | 31 | 98.92c | $+7.29 | $+0.00 | needs ~743 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9919 | 1110 | 1049 | 3 | 99.72c | $-26.42 | $-0.02 | needs ~1495 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15049 | 632 | 602 | 4 | 99.18c | $+79.17 | $+0.13 | needs ~389 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5981 | 5949 | 5856 | 436 | 92.78c | $-3339.69 | $-0.61 | needs ~821 more bets with no loss |

