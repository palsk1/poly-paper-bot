# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16412 coin-windows from 2026-11-10T10:30 to 2026-12-17T06:45 UTC (2090 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **238 of 16412** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11427 | 770 | 746 | 4 | 99.68c | $-23.85 | $-0.32 | needs ~2931 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9219 | 136 | 133 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2147 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11427 | 390 | 380 | 5 | 99.25c | $-22.56 | $-0.59 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13874 | 2898 | 2864 | 29 | 98.87c | $+2.38 | $+0.01 | needs ~752 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9063 | 1026 | 1002 | 3 | 99.71c | $-11.95 | $-0.12 | needs ~2688 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13643 | 582 | 571 | 4 | 99.11c | $+3.88 | $+0.07 | needs ~461 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5422 | 5394 | 5358 | 392 | 92.67c | $-228.30 | $-0.46 | needs ~674 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11427 | 770 | 724 | 4 | 99.68c | $-185.75 | $-0.25 | needs ~1969 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9219 | 136 | 129 | 0 | 99.80c | $+23.30 | $+0.18 | needs ~1150 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11427 | 390 | 345 | 5 | 99.25c | $-237.83 | $-0.67 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13874 | 2898 | 2785 | 29 | 98.90c | $+9.40 | $+0.00 | needs ~710 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9063 | 1026 | 975 | 3 | 99.72c | $-46.15 | $-0.05 | needs ~1574 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13643 | 582 | 554 | 4 | 99.13c | $+67.41 | $+0.12 | needs ~382 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5422 | 5394 | 5312 | 392 | 92.81c | $-2864.05 | $-0.58 | needs ~742 more bets with no loss |

