# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21317 coin-windows from 2026-11-10T10:30 to 2026-12-26T06:30 UTC (2635 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **302 of 21317** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14674 | 986 | 959 | 4 | 99.70c | $-21.41 | $-0.22 | needs ~3145 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11730 | 169 | 166 | 0 | 99.81c | $+1.45 | $+0.09 | needs ~2464 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14674 | 478 | 467 | 5 | 99.28c | $-17.71 | $-0.38 | needs ~874 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17948 | 3618 | 3575 | 35 | 98.91c | $+1.71 | $+0.00 | needs ~850 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11547 | 1319 | 1292 | 4 | 99.69c | $-13.85 | $-0.11 | needs ~2634 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17622 | 744 | 731 | 5 | 99.26c | $-4.10 | $-0.06 | needs ~737 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7037 | 6999 | 6958 | 509 | 92.68c | $-299.55 | $-0.46 | needs ~823 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14674 | 986 | 929 | 4 | 99.71c | $-145.63 | $-0.15 | needs ~1979 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11730 | 169 | 160 | 0 | 99.82c | $+27.02 | $+0.17 | needs ~1212 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14674 | 478 | 427 | 5 | 99.28c | $-190.41 | $-0.43 | needs ~854 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17948 | 3618 | 3473 | 35 | 98.94c | $+16.03 | $+0.00 | needs ~779 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11547 | 1319 | 1255 | 4 | 99.70c | $-43.67 | $-0.03 | needs ~1538 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17622 | 744 | 713 | 5 | 99.27c | $+0.03 | $+0.00 | needs ~597 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7037 | 6999 | 6899 | 509 | 92.80c | $-3632.73 | $-0.56 | needs ~894 more bets with no loss |

