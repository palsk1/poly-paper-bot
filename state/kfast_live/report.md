# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10949 coin-windows from 2026-11-10T10:30 to 2026-12-03T18:15 UTC (1483 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 10949** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7674 | 595 | 578 | 2 | 99.64c | $-5.71 | $-0.10 | needs ~1563 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6244 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7674 | 306 | 296 | 3 | 99.21c | $-7.33 | $-0.25 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9307 | 2106 | 2084 | 24 | 98.85c | $-22.98 | $-0.11 | needs ~931 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6150 | 782 | 765 | 3 | 99.70c | $-15.26 | $-0.20 | needs ~2690 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9149 | 446 | 438 | 3 | 99.02c | $+7.53 | $+0.17 | needs ~333 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3697 | 3675 | 3654 | 260 | 92.89c | $-157.94 | $-0.46 | needs ~535 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7674 | 595 | 562 | 2 | 99.65c | $-16.91 | $-0.03 | needs ~1061 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6244 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7674 | 306 | 270 | 3 | 99.20c | $-82.69 | $-0.30 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9307 | 2106 | 2035 | 24 | 98.88c | $-240.59 | $-0.12 | needs ~903 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6150 | 782 | 748 | 3 | 99.71c | $-96.77 | $-0.13 | needs ~1702 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9149 | 446 | 427 | 3 | 99.04c | $+96.92 | $+0.23 | needs ~283 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3697 | 3675 | 3624 | 260 | 93.02c | $-1944.54 | $-0.57 | needs ~582 more bets with no loss |

