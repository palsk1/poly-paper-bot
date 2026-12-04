# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11318 coin-windows from 2026-11-10T10:30 to 2026-12-04T21:00 UTC (1524 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11318** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7955 | 604 | 585 | 2 | 99.65c | $-5.70 | $-0.10 | needs ~1579 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6466 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7955 | 310 | 300 | 3 | 99.21c | $-7.13 | $-0.24 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9637 | 2153 | 2131 | 24 | 98.86c | $-20.30 | $-0.10 | needs ~915 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6370 | 799 | 781 | 3 | 99.70c | $-15.19 | $-0.19 | needs ~2729 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9476 | 451 | 442 | 3 | 99.03c | $+7.54 | $+0.17 | needs ~336 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3784 | 3761 | 3737 | 267 | 92.86c | $-165.11 | $-0.47 | needs ~545 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7955 | 604 | 569 | 2 | 99.65c | $-16.10 | $-0.03 | needs ~1065 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6466 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7955 | 310 | 274 | 3 | 99.21c | $-80.69 | $-0.29 | needs ~558 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9637 | 2153 | 2080 | 24 | 98.89c | $-215.38 | $-0.10 | needs ~888 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6370 | 799 | 762 | 3 | 99.71c | $-94.78 | $-0.12 | needs ~1711 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9476 | 451 | 429 | 3 | 99.05c | $+97.37 | $+0.22 | needs ~283 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3784 | 3761 | 3707 | 267 | 93.01c | $-2032.90 | $-0.58 | needs ~595 more bets with no loss |

