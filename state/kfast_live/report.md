# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14747 coin-windows from 2026-11-10T10:30 to 2026-12-12T07:15 UTC (1905 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **205 of 14747** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10331 | 708 | 686 | 2 | 99.67c | $-4.82 | $-0.07 | needs ~1702 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8343 | 122 | 119 | 0 | 99.81c | $+1.09 | $+0.09 | needs ~2397 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10331 | 362 | 352 | 3 | 99.25c | $-4.38 | $-0.12 | needs ~566 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12523 | 2660 | 2631 | 25 | 98.91c | $+9.35 | $+0.04 | needs ~663 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8198 | 935 | 912 | 3 | 99.72c | $-14.12 | $-0.15 | needs ~2906 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12320 | 522 | 512 | 3 | 99.13c | $+8.52 | $+0.17 | needs ~368 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4837 | 4811 | 4779 | 345 | 92.77c | $-204.12 | $-0.46 | needs ~629 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10331 | 708 | 668 | 2 | 99.68c | $+0.40 | $+0.00 | needs ~1090 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8343 | 122 | 116 | 0 | 99.81c | $+19.89 | $+0.17 | needs ~1233 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10331 | 362 | 321 | 3 | 99.24c | $-54.88 | $-0.17 | needs ~548 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12523 | 2660 | 2560 | 25 | 98.94c | $+80.40 | $+0.03 | needs ~627 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8198 | 935 | 888 | 3 | 99.73c | $-73.59 | $-0.08 | needs ~1720 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12320 | 522 | 497 | 3 | 99.15c | $+112.54 | $+0.22 | needs ~297 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4837 | 4811 | 4742 | 345 | 92.92c | $-2560.47 | $-0.58 | needs ~695 more bets with no loss |

