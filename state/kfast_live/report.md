# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22721 coin-windows from 2026-11-10T10:30 to 2026-12-28T11:30 UTC (2791 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **328 of 22721** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15572 | 1087 | 1059 | 4 | 99.69c | $-18.09 | $-0.17 | needs ~2782 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12409 | 195 | 192 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2636 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15572 | 521 | 510 | 5 | 99.26c | $-13.39 | $-0.26 | needs ~780 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19086 | 3846 | 3803 | 36 | 98.91c | $+12.68 | $+0.03 | needs ~752 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12221 | 1466 | 1438 | 4 | 99.70c | $-11.77 | $-0.08 | needs ~2609 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18738 | 818 | 805 | 5 | 99.28c | $-1.55 | $-0.02 | needs ~727 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7548 | 7507 | 7464 | 544 | 92.77c | $-368.76 | $-0.53 | needs ~949 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15572 | 1087 | 1029 | 4 | 99.69c | $-105.15 | $-0.10 | needs ~1742 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12409 | 195 | 186 | 0 | 99.82c | $+30.35 | $+0.16 | needs ~1231 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15572 | 521 | 466 | 5 | 99.25c | $-147.94 | $-0.31 | needs ~759 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19086 | 3846 | 3695 | 36 | 98.94c | $+130.65 | $+0.04 | needs ~672 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12221 | 1466 | 1401 | 4 | 99.70c | $-11.50 | $-0.01 | needs ~1455 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18738 | 818 | 787 | 5 | 99.30c | $+30.81 | $+0.04 | needs ~575 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7548 | 7507 | 7402 | 544 | 92.90c | $-4343.09 | $-0.63 | needs ~1022 more bets with no loss |

