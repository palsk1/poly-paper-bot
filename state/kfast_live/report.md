# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11426 coin-windows from 2026-11-10T10:30 to 2026-12-05T01:15 UTC (1536 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11426** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8030 | 607 | 588 | 2 | 99.65c | $-5.69 | $-0.10 | needs ~1585 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6518 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8030 | 312 | 302 | 3 | 99.21c | $-7.03 | $-0.23 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9729 | 2172 | 2150 | 24 | 98.86c | $-19.44 | $-0.09 | needs ~911 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6422 | 803 | 785 | 3 | 99.70c | $-15.19 | $-0.19 | needs ~2743 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9568 | 454 | 445 | 3 | 99.03c | $+7.55 | $+0.17 | needs ~338 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3817 | 3794 | 3770 | 268 | 92.89c | $-163.00 | $-0.46 | needs ~544 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8030 | 607 | 572 | 2 | 99.66c | $-15.74 | $-0.03 | needs ~1068 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6518 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8030 | 312 | 276 | 3 | 99.21c | $-79.69 | $-0.28 | needs ~558 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9729 | 2172 | 2099 | 24 | 98.90c | $-206.58 | $-0.10 | needs ~884 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6422 | 803 | 766 | 3 | 99.71c | $-94.42 | $-0.12 | needs ~1715 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9568 | 454 | 432 | 3 | 99.05c | $+97.73 | $+0.22 | needs ~284 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3817 | 3794 | 3740 | 268 | 93.03c | $-2012.47 | $-0.57 | needs ~595 more bets with no loss |

