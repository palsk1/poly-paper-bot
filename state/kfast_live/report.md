# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14945 coin-windows from 2026-11-10T10:30 to 2026-12-12T22:00 UTC (1927 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **211 of 14945** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10455 | 724 | 702 | 3 | 99.67c | $-14.50 | $-0.21 | needs ~2309 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8442 | 126 | 123 | 0 | 99.81c | $+1.09 | $+0.09 | needs ~2477 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10455 | 368 | 358 | 4 | 99.25c | $-13.94 | $-0.39 | needs ~742 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12669 | 2693 | 2663 | 26 | 98.89c | $+6.06 | $+0.02 | needs ~699 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8297 | 957 | 934 | 3 | 99.72c | $-13.84 | $-0.15 | needs ~2910 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12463 | 535 | 525 | 3 | 99.13c | $+9.22 | $+0.18 | needs ~361 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4925 | 4899 | 4867 | 351 | 92.75c | $-194.31 | $-0.43 | needs ~616 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10455 | 724 | 683 | 3 | 99.68c | $-95.40 | $-0.14 | needs ~1537 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8442 | 126 | 120 | 0 | 99.82c | $+20.25 | $+0.17 | needs ~1250 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10455 | 368 | 327 | 4 | 99.24c | $-150.50 | $-0.45 | needs ~721 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12669 | 2693 | 2592 | 26 | 98.93c | $+47.69 | $+0.02 | needs ~661 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8297 | 957 | 909 | 3 | 99.73c | $-69.30 | $-0.08 | needs ~1711 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12463 | 535 | 509 | 3 | 99.15c | $+120.29 | $+0.23 | needs ~288 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4925 | 4899 | 4829 | 351 | 92.90c | $-2471.57 | $-0.55 | needs ~682 more bets with no loss |

