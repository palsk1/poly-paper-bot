# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11966 coin-windows from 2026-11-10T10:30 to 2026-12-05T21:30 UTC (1596 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **178 of 11966** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8441 | 621 | 602 | 2 | 99.65c | $-5.64 | $-0.09 | needs ~1616 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6858 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8441 | 324 | 314 | 3 | 99.22c | $-6.43 | $-0.20 | needs ~577 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10203 | 2247 | 2222 | 24 | 98.89c | $-16.81 | $-0.08 | needs ~903 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6750 | 832 | 814 | 3 | 99.71c | $-15.06 | $-0.19 | needs ~2812 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10033 | 463 | 454 | 3 | 99.05c | $+7.58 | $+0.17 | needs ~344 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3953 | 3930 | 3905 | 278 | 92.86c | $-161.47 | $-0.44 | needs ~545 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8441 | 621 | 585 | 2 | 99.66c | $-14.11 | $-0.02 | needs ~1077 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6858 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8441 | 324 | 287 | 3 | 99.22c | $-73.97 | $-0.25 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10203 | 2247 | 2170 | 24 | 98.92c | $-179.64 | $-0.08 | needs ~874 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6750 | 832 | 793 | 3 | 99.72c | $-90.84 | $-0.11 | needs ~1732 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10033 | 463 | 440 | 3 | 99.07c | $+98.75 | $+0.22 | needs ~287 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3953 | 3930 | 3873 | 278 | 93.00c | $-2019.09 | $-0.56 | needs ~597 more bets with no loss |

