# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14657 coin-windows from 2026-11-10T10:30 to 2026-12-12T04:45 UTC (1895 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **203 of 14657** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10277 | 699 | 678 | 2 | 99.67c | $-4.83 | $-0.07 | needs ~1685 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8307 | 118 | 115 | 0 | 99.80c | $+1.08 | $+0.09 | needs ~2339 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10277 | 359 | 349 | 3 | 99.25c | $-4.53 | $-0.13 | needs ~566 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12447 | 2629 | 2600 | 24 | 98.90c | $+16.95 | $+0.07 | needs ~571 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8167 | 932 | 909 | 3 | 99.72c | $-14.22 | $-0.16 | needs ~2921 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12248 | 518 | 508 | 3 | 99.12c | $+8.49 | $+0.17 | needs ~365 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4795 | 4769 | 4738 | 342 | 92.75c | $-191.38 | $-0.43 | needs ~608 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10277 | 699 | 660 | 2 | 99.68c | $-0.48 | $-0.00 | needs ~1085 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8307 | 118 | 112 | 0 | 99.81c | $+19.46 | $+0.17 | needs ~1219 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10277 | 359 | 318 | 3 | 99.24c | $-56.38 | $-0.17 | needs ~548 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12447 | 2629 | 2532 | 24 | 98.94c | $+156.29 | $+0.06 | needs ~537 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8167 | 932 | 885 | 3 | 99.73c | $-74.59 | $-0.08 | needs ~1726 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12248 | 518 | 493 | 3 | 99.14c | $+111.98 | $+0.22 | needs ~295 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4795 | 4769 | 4701 | 342 | 92.90c | $-2428.47 | $-0.55 | needs ~673 more bets with no loss |

