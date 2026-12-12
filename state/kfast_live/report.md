# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14702 coin-windows from 2026-11-10T10:30 to 2026-12-12T06:00 UTC (1900 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **204 of 14702** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10300 | 704 | 683 | 2 | 99.67c | $-4.82 | $-0.07 | needs ~1696 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8324 | 121 | 118 | 0 | 99.81c | $+1.09 | $+0.09 | needs ~2376 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10300 | 360 | 350 | 3 | 99.25c | $-4.48 | $-0.13 | needs ~566 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12485 | 2648 | 2619 | 24 | 98.91c | $+17.54 | $+0.07 | needs ~568 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8180 | 933 | 910 | 3 | 99.72c | $-14.20 | $-0.16 | needs ~2919 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12287 | 520 | 510 | 3 | 99.13c | $+8.50 | $+0.17 | needs ~367 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4820 | 4794 | 4763 | 343 | 92.77c | $-190.87 | $-0.43 | needs ~609 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10300 | 704 | 665 | 2 | 99.68c | $+0.05 | $+0.00 | needs ~1089 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8324 | 121 | 115 | 0 | 99.81c | $+19.80 | $+0.17 | needs ~1228 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10300 | 360 | 319 | 3 | 99.24c | $-55.88 | $-0.17 | needs ~548 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12485 | 2648 | 2549 | 24 | 98.94c | $+162.44 | $+0.06 | needs ~533 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8180 | 933 | 886 | 3 | 99.73c | $-74.32 | $-0.08 | needs ~1724 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12287 | 520 | 495 | 3 | 99.14c | $+112.25 | $+0.22 | needs ~296 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4820 | 4794 | 4726 | 343 | 92.91c | $-2426.07 | $-0.55 | needs ~674 more bets with no loss |

