# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11516 coin-windows from 2026-11-10T10:30 to 2026-12-05T03:45 UTC (1546 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11516** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8104 | 608 | 589 | 2 | 99.65c | $-5.69 | $-0.10 | needs ~1588 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6580 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8104 | 312 | 302 | 3 | 99.21c | $-7.03 | $-0.23 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9812 | 2179 | 2157 | 24 | 98.87c | $-19.23 | $-0.09 | needs ~911 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6485 | 807 | 789 | 3 | 99.71c | $-15.19 | $-0.19 | needs ~2757 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9648 | 454 | 445 | 3 | 99.03c | $+7.55 | $+0.17 | needs ~338 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3833 | 3810 | 3786 | 270 | 92.88c | $-166.00 | $-0.47 | needs ~549 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8104 | 608 | 573 | 2 | 99.66c | $-15.65 | $-0.03 | needs ~1069 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6580 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8104 | 312 | 276 | 3 | 99.21c | $-79.69 | $-0.28 | needs ~558 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9812 | 2179 | 2106 | 24 | 98.90c | $-204.09 | $-0.10 | needs ~884 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6485 | 807 | 770 | 3 | 99.71c | $-94.06 | $-0.12 | needs ~1720 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9648 | 454 | 432 | 3 | 99.05c | $+97.73 | $+0.22 | needs ~284 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3833 | 3810 | 3756 | 270 | 93.02c | $-2041.68 | $-0.58 | needs ~599 more bets with no loss |

