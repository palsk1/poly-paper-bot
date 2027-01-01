# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25157 coin-windows from 2026-11-10T10:30 to 2027-01-01T06:30 UTC (3062 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **369 of 25157** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17186 | 1167 | 1139 | 4 | 99.68c | $-16.20 | $-0.14 | needs ~2665 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13652 | 204 | 201 | 0 | 99.79c | $+2.09 | $+0.10 | needs ~2008 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17186 | 567 | 556 | 5 | 99.26c | $-10.14 | $-0.18 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21089 | 4146 | 4103 | 40 | 98.90c | $+6.90 | $+0.02 | needs ~843 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13426 | 1568 | 1540 | 4 | 99.71c | $-11.04 | $-0.07 | needs ~2687 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20714 | 892 | 878 | 6 | 99.30c | $-9.12 | $-0.10 | needs ~930 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8303 | 8257 | 8213 | 602 | 92.77c | $-434.54 | $-0.57 | needs ~1066 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17186 | 1167 | 1106 | 4 | 99.69c | $-80.72 | $-0.07 | needs ~1641 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13652 | 204 | 193 | 0 | 99.80c | $+36.27 | $+0.19 | needs ~1040 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17186 | 567 | 509 | 5 | 99.25c | $-115.88 | $-0.22 | needs ~713 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21089 | 4146 | 3981 | 40 | 98.92c | $+78.56 | $+0.02 | needs ~745 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13426 | 1568 | 1501 | 4 | 99.71c | $+3.95 | $+0.00 | needs ~1441 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20714 | 892 | 859 | 6 | 99.32c | $-39.41 | $-0.05 | needs ~742 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8303 | 8257 | 8142 | 602 | 92.88c | $-5037.61 | $-0.66 | needs ~1140 more bets with no loss |

