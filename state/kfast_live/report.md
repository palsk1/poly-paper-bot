# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20246 coin-windows from 2026-11-10T10:30 to 2026-12-24T14:00 UTC (2516 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **285 of 20246** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13931 | 935 | 908 | 4 | 99.69c | $-21.77 | $-0.24 | needs ~3054 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11133 | 154 | 151 | 0 | 99.80c | $+1.40 | $+0.09 | needs ~2326 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13931 | 461 | 451 | 5 | 99.28c | $-18.59 | $-0.41 | needs ~881 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17040 | 3469 | 3427 | 35 | 98.90c | $-10.97 | $-0.03 | needs ~974 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10945 | 1224 | 1197 | 3 | 99.72c | $-8.83 | $-0.07 | needs ~2558 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16737 | 698 | 685 | 5 | 99.22c | $-4.69 | $-0.07 | needs ~708 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6695 | 6660 | 6619 | 496 | 92.65c | $-386.60 | $-0.63 | needs ~941 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13931 | 935 | 879 | 4 | 99.70c | $-153.40 | $-0.17 | needs ~1959 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11133 | 154 | 146 | 0 | 99.81c | $+25.28 | $+0.17 | needs ~1188 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13931 | 461 | 413 | 5 | 99.28c | $-198.70 | $-0.47 | needs ~861 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17040 | 3469 | 3328 | 35 | 98.93c | $-113.84 | $-0.03 | needs ~907 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10945 | 1224 | 1161 | 3 | 99.72c | $-1.03 | $-0.00 | needs ~1410 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16737 | 698 | 667 | 5 | 99.24c | $-9.62 | $-0.01 | needs ~583 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6695 | 6660 | 6561 | 496 | 92.78c | $-4496.54 | $-0.73 | needs ~1012 more bets with no loss |

