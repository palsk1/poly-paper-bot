# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21002 coin-windows from 2026-11-10T10:30 to 2026-12-25T19:15 UTC (2600 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **296 of 21002** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14461 | 963 | 936 | 4 | 99.70c | $-21.63 | $-0.23 | needs ~3118 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11555 | 158 | 155 | 0 | 99.81c | $+1.40 | $+0.09 | needs ~2388 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14461 | 471 | 460 | 5 | 99.28c | $-18.13 | $-0.39 | needs ~879 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17687 | 3570 | 3527 | 35 | 98.90c | $-1.36 | $-0.00 | needs ~877 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11373 | 1276 | 1249 | 3 | 99.72c | $-8.34 | $-0.07 | needs ~2581 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17367 | 727 | 714 | 5 | 99.24c | $-4.24 | $-0.06 | needs ~724 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6922 | 6885 | 6844 | 505 | 92.67c | $-329.47 | $-0.52 | needs ~863 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14461 | 963 | 907 | 4 | 99.70c | $-149.61 | $-0.16 | needs ~1976 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11555 | 158 | 150 | 0 | 99.81c | $+25.64 | $+0.17 | needs ~1201 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14461 | 471 | 421 | 5 | 99.28c | $-194.38 | $-0.45 | needs ~858 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17687 | 3570 | 3425 | 35 | 98.93c | $-15.75 | $-0.00 | needs ~807 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11373 | 1276 | 1213 | 3 | 99.73c | $+8.09 | $+0.01 | needs ~1392 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17367 | 727 | 696 | 5 | 99.26c | $-2.70 | $-0.00 | needs ~590 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6922 | 6885 | 6786 | 505 | 92.79c | $-3928.31 | $-0.62 | needs ~934 more bets with no loss |

