# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18689 coin-windows from 2026-11-10T10:30 to 2026-12-22T03:45 UTC (2343 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **265 of 18689** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12921 | 870 | 844 | 4 | 99.69c | $-22.66 | $-0.27 | needs ~3029 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10361 | 146 | 143 | 0 | 99.80c | $+1.36 | $+0.10 | needs ~2272 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12921 | 435 | 425 | 5 | 99.27c | $-20.15 | $-0.47 | needs ~897 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15764 | 3234 | 3196 | 32 | 98.90c | $-1.82 | $-0.01 | needs ~846 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10184 | 1148 | 1123 | 3 | 99.71c | $-9.45 | $-0.08 | needs ~2506 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15484 | 650 | 638 | 5 | 99.18c | $-5.06 | $-0.08 | needs ~670 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6168 | 6134 | 6094 | 453 | 92.66c | $-324.43 | $-0.57 | needs ~835 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12921 | 870 | 815 | 4 | 99.69c | $-166.49 | $-0.20 | needs ~1967 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10361 | 146 | 138 | 0 | 99.81c | $+24.30 | $+0.17 | needs ~1174 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12921 | 435 | 388 | 5 | 99.27c | $-213.68 | $-0.53 | needs ~873 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15764 | 3234 | 3104 | 32 | 98.93c | $-27.97 | $-0.01 | needs ~791 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10184 | 1148 | 1087 | 3 | 99.72c | $-12.86 | $-0.01 | needs ~1422 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15484 | 650 | 620 | 5 | 99.19c | $-17.01 | $-0.03 | needs ~560 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6168 | 6134 | 6036 | 453 | 92.79c | $-3869.01 | $-0.68 | needs ~905 more bets with no loss |

