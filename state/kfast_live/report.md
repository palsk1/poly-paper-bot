# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11156 coin-windows from 2026-11-10T10:30 to 2026-12-04T13:15 UTC (1506 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11156** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7827 | 601 | 584 | 2 | 99.65c | $-5.68 | $-0.10 | needs ~1575 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6362 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7827 | 308 | 298 | 3 | 99.21c | $-7.23 | $-0.24 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9491 | 2134 | 2112 | 24 | 98.85c | $-21.15 | $-0.10 | needs ~918 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6268 | 794 | 776 | 3 | 99.70c | $-15.20 | $-0.20 | needs ~2713 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9333 | 450 | 441 | 3 | 99.03c | $+7.54 | $+0.17 | needs ~335 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3751 | 3728 | 3706 | 264 | 92.88c | $-162.11 | $-0.47 | needs ~542 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7827 | 601 | 568 | 2 | 99.65c | $-16.17 | $-0.03 | needs ~1066 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6362 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7827 | 308 | 272 | 3 | 99.20c | $-81.69 | $-0.29 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9491 | 2134 | 2063 | 24 | 98.89c | $-223.67 | $-0.11 | needs ~892 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6268 | 794 | 758 | 3 | 99.71c | $-95.31 | $-0.12 | needs ~1706 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9333 | 450 | 429 | 3 | 99.05c | $+97.31 | $+0.22 | needs ~283 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3751 | 3728 | 3676 | 264 | 93.02c | $-1994.00 | $-0.58 | needs ~591 more bets with no loss |

