# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22406 coin-windows from 2026-11-10T10:30 to 2026-12-27T20:15 UTC (2756 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **326 of 22406** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15337 | 1071 | 1043 | 4 | 99.69c | $-18.39 | $-0.18 | needs ~2793 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12217 | 193 | 190 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2608 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15337 | 511 | 500 | 5 | 99.25c | $-13.95 | $-0.28 | needs ~785 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18807 | 3807 | 3764 | 36 | 98.91c | $+10.12 | $+0.03 | needs ~776 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12031 | 1445 | 1417 | 4 | 99.69c | $-11.92 | $-0.08 | needs ~2592 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18463 | 809 | 796 | 5 | 99.28c | $-1.63 | $-0.02 | needs ~721 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7471 | 7431 | 7389 | 537 | 92.76c | $-341.47 | $-0.50 | needs ~905 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15337 | 1071 | 1013 | 4 | 99.69c | $-109.30 | $-0.11 | needs ~1754 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12217 | 193 | 184 | 0 | 99.82c | $+30.17 | $+0.16 | needs ~1227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15337 | 511 | 457 | 5 | 99.25c | $-153.40 | $-0.32 | needs ~764 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18807 | 3807 | 3656 | 36 | 98.93c | $+103.71 | $+0.03 | needs ~697 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12031 | 1445 | 1380 | 4 | 99.70c | $-14.68 | $-0.01 | needs ~1456 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18463 | 809 | 778 | 5 | 99.29c | $+29.41 | $+0.04 | needs ~572 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7471 | 7431 | 7327 | 537 | 92.89c | $-4071.17 | $-0.59 | needs ~979 more bets with no loss |

