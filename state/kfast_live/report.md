# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15008 coin-windows from 2026-11-10T10:30 to 2026-12-13T08:00 UTC (1934 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **212 of 15008** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10496 | 727 | 704 | 3 | 99.67c | $-14.50 | $-0.21 | needs ~2314 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8477 | 127 | 124 | 0 | 99.81c | $+1.09 | $+0.09 | needs ~2497 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10496 | 371 | 361 | 4 | 99.25c | $-13.79 | $-0.38 | needs ~741 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12717 | 2703 | 2673 | 26 | 98.90c | $+6.50 | $+0.02 | needs ~696 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8331 | 963 | 940 | 3 | 99.72c | $-13.64 | $-0.15 | needs ~2882 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12512 | 539 | 529 | 3 | 99.13c | $+9.86 | $+0.19 | needs ~349 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4950 | 4924 | 4891 | 352 | 92.75c | $-185.04 | $-0.41 | needs ~601 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10496 | 727 | 685 | 3 | 99.68c | $-95.14 | $-0.14 | needs ~1538 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8477 | 127 | 121 | 0 | 99.82c | $+20.34 | $+0.17 | needs ~1254 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10496 | 371 | 330 | 4 | 99.25c | $-149.00 | $-0.44 | needs ~721 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12717 | 2703 | 2602 | 26 | 98.93c | $+52.19 | $+0.02 | needs ~658 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8331 | 963 | 915 | 3 | 99.73c | $-67.36 | $-0.07 | needs ~1700 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12512 | 539 | 513 | 3 | 99.14c | $+126.57 | $+0.24 | needs ~279 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4950 | 4924 | 4853 | 352 | 92.89c | $-2379.21 | $-0.52 | needs ~668 more bets with no loss |

