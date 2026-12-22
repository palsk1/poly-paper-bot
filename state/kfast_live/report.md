# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18599 coin-windows from 2026-11-10T10:30 to 2026-12-22T01:15 UTC (2333 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **264 of 18599** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12850 | 864 | 838 | 4 | 99.69c | $-22.84 | $-0.27 | needs ~3048 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10300 | 144 | 141 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2258 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12850 | 432 | 422 | 5 | 99.27c | $-20.37 | $-0.48 | needs ~900 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15683 | 3223 | 3185 | 32 | 98.89c | $-2.61 | $-0.01 | needs ~853 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10126 | 1141 | 1116 | 3 | 99.71c | $-9.49 | $-0.09 | needs ~2498 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15404 | 644 | 632 | 5 | 99.17c | $-5.11 | $-0.08 | needs ~666 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6146 | 6112 | 6072 | 453 | 92.66c | $-334.92 | $-0.59 | needs ~850 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12850 | 864 | 809 | 4 | 99.69c | $-168.70 | $-0.21 | needs ~1979 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10300 | 144 | 136 | 0 | 99.81c | $+24.03 | $+0.18 | needs ~1172 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12850 | 432 | 385 | 5 | 99.27c | $-215.94 | $-0.54 | needs ~877 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15683 | 3223 | 3093 | 32 | 98.93c | $-36.16 | $-0.01 | needs ~798 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10126 | 1141 | 1080 | 3 | 99.72c | $-13.85 | $-0.01 | needs ~1422 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15404 | 644 | 614 | 5 | 99.19c | $-18.01 | $-0.03 | needs ~557 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6146 | 6112 | 6014 | 453 | 92.79c | $-3973.39 | $-0.71 | needs ~919 more bets with no loss |

