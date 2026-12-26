# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21497 coin-windows from 2026-11-10T10:30 to 2026-12-26T13:15 UTC (2655 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **309 of 21497** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14765 | 1000 | 972 | 4 | 99.70c | $-20.77 | $-0.21 | needs ~3048 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11796 | 173 | 170 | 0 | 99.81c | $+1.46 | $+0.09 | needs ~2505 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14765 | 481 | 470 | 5 | 99.27c | $-17.03 | $-0.36 | needs ~852 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18077 | 3649 | 3606 | 35 | 98.91c | $+4.49 | $+0.01 | needs ~823 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11614 | 1337 | 1310 | 4 | 99.69c | $-13.73 | $-0.10 | needs ~2653 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17750 | 760 | 747 | 5 | 99.26c | $-3.38 | $-0.05 | needs ~730 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7128 | 7090 | 7048 | 511 | 92.70c | $-270.40 | $-0.41 | needs ~783 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14765 | 1000 | 942 | 4 | 99.70c | $-138.11 | $-0.14 | needs ~1919 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11796 | 173 | 164 | 0 | 99.82c | $+27.47 | $+0.17 | needs ~1219 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14765 | 481 | 430 | 5 | 99.27c | $-183.59 | $-0.41 | needs ~831 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18077 | 3649 | 3504 | 35 | 98.94c | $+44.59 | $+0.01 | needs ~751 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11614 | 1337 | 1273 | 4 | 99.70c | $-41.00 | $-0.03 | needs ~1539 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17750 | 760 | 729 | 5 | 99.27c | $+8.31 | $+0.01 | needs ~589 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7128 | 7090 | 6989 | 511 | 92.82c | $-3343.86 | $-0.51 | needs ~853 more bets with no loss |

