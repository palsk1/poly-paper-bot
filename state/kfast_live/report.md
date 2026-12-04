# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11363 coin-windows from 2026-11-10T10:30 to 2026-12-04T22:15 UTC (1529 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11363** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7985 | 605 | 586 | 2 | 99.65c | $-5.70 | $-0.10 | needs ~1581 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6489 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7985 | 311 | 301 | 3 | 99.21c | $-7.08 | $-0.23 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9676 | 2163 | 2141 | 24 | 98.86c | $-19.81 | $-0.09 | needs ~912 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6393 | 801 | 783 | 3 | 99.70c | $-15.19 | $-0.19 | needs ~2736 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9515 | 452 | 443 | 3 | 99.03c | $+7.55 | $+0.17 | needs ~336 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3799 | 3776 | 3752 | 267 | 92.88c | $-160.01 | $-0.46 | needs ~538 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7985 | 605 | 570 | 2 | 99.65c | $-16.01 | $-0.03 | needs ~1067 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6489 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7985 | 311 | 275 | 3 | 99.21c | $-80.19 | $-0.28 | needs ~558 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9676 | 2163 | 2090 | 24 | 98.90c | $-210.52 | $-0.10 | needs ~886 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6393 | 801 | 764 | 3 | 99.71c | $-94.60 | $-0.12 | needs ~1713 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9515 | 452 | 430 | 3 | 99.05c | $+97.55 | $+0.22 | needs ~283 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3799 | 3776 | 3722 | 267 | 93.02c | $-1982.08 | $-0.57 | needs ~589 more bets with no loss |

