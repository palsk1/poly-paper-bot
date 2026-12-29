# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23333 coin-windows from 2026-11-10T10:30 to 2026-12-29T12:15 UTC (2859 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **339 of 23333** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15966 | 1113 | 1085 | 4 | 99.69c | $-17.76 | $-0.16 | needs ~2792 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12718 | 199 | 196 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2691 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15966 | 529 | 518 | 5 | 99.26c | $-12.91 | $-0.25 | needs ~776 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19580 | 3932 | 3889 | 38 | 98.91c | $+2.46 | $+0.01 | needs ~875 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12515 | 1496 | 1468 | 4 | 99.70c | $-11.58 | $-0.08 | needs ~2636 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19223 | 842 | 829 | 5 | 99.30c | $-1.42 | $-0.02 | needs ~744 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7762 | 7719 | 7676 | 563 | 92.78c | $-415.84 | $-0.58 | needs ~1026 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15966 | 1113 | 1053 | 4 | 99.69c | $-100.02 | $-0.09 | needs ~1734 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12718 | 199 | 188 | 0 | 99.82c | $+30.60 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15966 | 529 | 473 | 5 | 99.25c | $-143.39 | $-0.29 | needs ~754 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19580 | 3932 | 3777 | 38 | 98.93c | $+29.45 | $+0.01 | needs ~789 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12515 | 1496 | 1431 | 4 | 99.71c | $-7.14 | $-0.00 | needs ~1453 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19223 | 842 | 811 | 5 | 99.31c | $+34.01 | $+0.04 | needs ~584 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7762 | 7719 | 7611 | 563 | 92.90c | $-4822.14 | $-0.68 | needs ~1100 more bets with no loss |

