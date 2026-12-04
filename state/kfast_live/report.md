# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11273 coin-windows from 2026-11-10T10:30 to 2026-12-04T19:45 UTC (1519 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11273** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7916 | 604 | 585 | 2 | 99.65c | $-5.70 | $-0.10 | needs ~1579 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6429 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7916 | 310 | 300 | 3 | 99.21c | $-7.13 | $-0.24 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9595 | 2151 | 2129 | 24 | 98.86c | $-20.33 | $-0.10 | needs ~915 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6336 | 799 | 781 | 3 | 99.70c | $-15.19 | $-0.19 | needs ~2729 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9434 | 451 | 442 | 3 | 99.03c | $+7.54 | $+0.17 | needs ~336 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3779 | 3756 | 3732 | 267 | 92.87c | $-169.83 | $-0.49 | needs ~552 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7916 | 604 | 569 | 2 | 99.65c | $-16.10 | $-0.03 | needs ~1065 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6429 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7916 | 310 | 274 | 3 | 99.21c | $-80.69 | $-0.29 | needs ~558 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9595 | 2151 | 2078 | 24 | 98.89c | $-215.76 | $-0.10 | needs ~888 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6336 | 799 | 762 | 3 | 99.71c | $-94.78 | $-0.12 | needs ~1711 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9434 | 451 | 429 | 3 | 99.05c | $+97.37 | $+0.22 | needs ~283 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3779 | 3756 | 3702 | 267 | 93.01c | $-2079.29 | $-0.60 | needs ~603 more bets with no loss |

