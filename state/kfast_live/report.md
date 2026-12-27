# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22244 coin-windows from 2026-11-10T10:30 to 2026-12-27T14:15 UTC (2738 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **323 of 22244** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15242 | 1059 | 1031 | 4 | 99.68c | $-18.51 | $-0.18 | needs ~2782 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12149 | 188 | 185 | 0 | 99.82c | $+1.53 | $+0.08 | needs ~2593 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15242 | 506 | 495 | 5 | 99.25c | $-14.19 | $-0.29 | needs ~786 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18684 | 3780 | 3737 | 36 | 98.91c | $+8.07 | $+0.02 | needs ~795 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11964 | 1434 | 1406 | 4 | 99.69c | $-12.16 | $-0.09 | needs ~2606 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18346 | 801 | 788 | 5 | 99.27c | $-1.79 | $-0.02 | needs ~719 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7406 | 7367 | 7325 | 530 | 92.76c | $-310.20 | $-0.45 | needs ~856 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15242 | 1059 | 1001 | 4 | 99.69c | $-111.40 | $-0.11 | needs ~1753 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12149 | 188 | 179 | 0 | 99.82c | $+29.45 | $+0.16 | needs ~1227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15242 | 506 | 453 | 5 | 99.25c | $-155.77 | $-0.33 | needs ~765 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18684 | 3780 | 3630 | 36 | 98.93c | $+82.79 | $+0.02 | needs ~717 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11964 | 1434 | 1369 | 4 | 99.70c | $-17.84 | $-0.01 | needs ~1468 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18346 | 801 | 770 | 5 | 99.29c | $+27.21 | $+0.04 | needs ~571 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7406 | 7367 | 7263 | 530 | 92.88c | $-3754.59 | $-0.55 | needs ~928 more bets with no loss |

