# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14810 coin-windows from 2026-11-10T10:30 to 2026-12-12T18:15 UTC (1912 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **206 of 14810** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10371 | 713 | 691 | 2 | 99.67c | $-4.80 | $-0.07 | needs ~1713 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8376 | 123 | 120 | 0 | 99.81c | $+1.09 | $+0.09 | needs ~2417 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10371 | 363 | 353 | 3 | 99.25c | $-4.33 | $-0.12 | needs ~566 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12571 | 2673 | 2643 | 25 | 98.91c | $+10.42 | $+0.04 | needs ~652 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8230 | 942 | 919 | 3 | 99.72c | $-14.05 | $-0.15 | needs ~2912 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12366 | 524 | 514 | 3 | 99.13c | $+8.52 | $+0.17 | needs ~369 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4864 | 4838 | 4806 | 345 | 92.79c | $-193.71 | $-0.43 | needs ~616 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10371 | 713 | 673 | 2 | 99.68c | $+0.94 | $+0.00 | needs ~1093 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8376 | 123 | 117 | 0 | 99.81c | $+19.98 | $+0.17 | needs ~1237 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10371 | 363 | 322 | 3 | 99.24c | $-54.38 | $-0.16 | needs ~548 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12571 | 2673 | 2572 | 25 | 98.94c | $+91.10 | $+0.04 | needs ~615 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8230 | 942 | 894 | 3 | 99.73c | $-72.42 | $-0.08 | needs ~1719 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12366 | 524 | 499 | 3 | 99.15c | $+112.72 | $+0.22 | needs ~298 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4864 | 4838 | 4769 | 345 | 92.94c | $-2457.67 | $-0.55 | needs ~682 more bets with no loss |

