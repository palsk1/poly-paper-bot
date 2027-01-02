# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25697 coin-windows from 2026-11-10T10:30 to 2027-01-02T01:45 UTC (3122 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **375 of 25697** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17572 | 1182 | 1154 | 4 | 99.68c | $-15.88 | $-0.14 | needs ~2649 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13965 | 209 | 206 | 0 | 99.80c | $+2.09 | $+0.10 | needs ~2058 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17572 | 576 | 565 | 5 | 99.26c | $-9.58 | $-0.17 | needs ~729 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21563 | 4200 | 4157 | 40 | 98.90c | $+11.79 | $+0.03 | needs ~794 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13731 | 1595 | 1567 | 4 | 99.71c | $-10.92 | $-0.07 | needs ~2716 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21187 | 908 | 894 | 6 | 99.31c | $-8.39 | $-0.09 | needs ~920 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8430 | 8384 | 8340 | 610 | 92.77c | $-433.94 | $-0.56 | needs ~1069 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17572 | 1182 | 1121 | 4 | 99.69c | $-76.46 | $-0.07 | needs ~1626 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13965 | 209 | 198 | 0 | 99.80c | $+36.72 | $+0.18 | needs ~1051 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17572 | 576 | 518 | 5 | 99.25c | $-110.16 | $-0.21 | needs ~707 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21563 | 4200 | 4033 | 40 | 98.92c | $+128.43 | $+0.03 | needs ~695 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13731 | 1595 | 1527 | 4 | 99.71c | $+7.47 | $+0.00 | needs ~1441 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21187 | 908 | 875 | 6 | 99.32c | $-30.95 | $-0.04 | needs ~731 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8430 | 8384 | 8269 | 610 | 92.89c | $-5039.66 | $-0.65 | needs ~1145 more bets with no loss |

