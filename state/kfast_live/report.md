# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11381 coin-windows from 2026-11-10T10:30 to 2026-12-04T22:45 UTC (1531 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11381** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7999 | 605 | 586 | 2 | 99.65c | $-5.70 | $-0.10 | needs ~1581 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6498 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7999 | 312 | 302 | 3 | 99.21c | $-7.03 | $-0.23 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9691 | 2165 | 2143 | 24 | 98.86c | $-19.77 | $-0.09 | needs ~913 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6403 | 802 | 784 | 3 | 99.70c | $-15.19 | $-0.19 | needs ~2739 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9531 | 453 | 444 | 3 | 99.03c | $+7.55 | $+0.17 | needs ~337 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3802 | 3779 | 3755 | 268 | 92.87c | $-164.61 | $-0.47 | needs ~545 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7999 | 605 | 570 | 2 | 99.65c | $-16.01 | $-0.03 | needs ~1067 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6498 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7999 | 312 | 276 | 3 | 99.21c | $-79.69 | $-0.28 | needs ~558 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9691 | 2165 | 2092 | 24 | 98.90c | $-210.08 | $-0.10 | needs ~886 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6403 | 802 | 765 | 3 | 99.71c | $-94.51 | $-0.12 | needs ~1714 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9531 | 453 | 431 | 3 | 99.05c | $+97.64 | $+0.22 | needs ~284 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3802 | 3779 | 3725 | 268 | 93.01c | $-2027.93 | $-0.58 | needs ~595 more bets with no loss |

