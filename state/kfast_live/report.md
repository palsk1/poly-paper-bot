# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11111 coin-windows from 2026-11-10T10:30 to 2026-12-04T12:00 UTC (1501 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11111** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7792 | 600 | 583 | 2 | 99.65c | $-5.68 | $-0.10 | needs ~1572 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6337 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7792 | 308 | 298 | 3 | 99.21c | $-7.23 | $-0.24 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9452 | 2132 | 2110 | 24 | 98.85c | $-21.21 | $-0.10 | needs ~918 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6242 | 792 | 774 | 3 | 99.70c | $-15.21 | $-0.20 | needs ~2709 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9293 | 450 | 441 | 3 | 99.03c | $+7.54 | $+0.17 | needs ~335 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3743 | 3720 | 3698 | 263 | 92.89c | $-160.11 | $-0.46 | needs ~539 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7792 | 600 | 567 | 2 | 99.65c | $-16.26 | $-0.03 | needs ~1065 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6337 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7792 | 308 | 272 | 3 | 99.20c | $-81.69 | $-0.29 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9452 | 2132 | 2061 | 24 | 98.89c | $-224.33 | $-0.11 | needs ~892 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6242 | 792 | 756 | 3 | 99.71c | $-95.58 | $-0.13 | needs ~1705 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9293 | 450 | 429 | 3 | 99.05c | $+97.31 | $+0.22 | needs ~283 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3743 | 3720 | 3668 | 263 | 93.03c | $-1973.73 | $-0.57 | needs ~588 more bets with no loss |

