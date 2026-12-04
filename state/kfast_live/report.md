# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11183 coin-windows from 2026-11-10T10:30 to 2026-12-04T14:00 UTC (1509 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11183** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7844 | 602 | 585 | 2 | 99.65c | $-5.68 | $-0.10 | needs ~1577 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6376 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7844 | 309 | 299 | 3 | 99.21c | $-7.18 | $-0.24 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9513 | 2139 | 2117 | 24 | 98.86c | $-21.02 | $-0.10 | needs ~919 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6282 | 795 | 777 | 3 | 99.70c | $-15.20 | $-0.20 | needs ~2717 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9354 | 451 | 442 | 3 | 99.03c | $+7.54 | $+0.17 | needs ~336 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3760 | 3737 | 3715 | 266 | 92.86c | $-168.28 | $-0.49 | needs ~550 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7844 | 602 | 569 | 2 | 99.65c | $-16.08 | $-0.03 | needs ~1067 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6376 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7844 | 309 | 273 | 3 | 99.20c | $-81.19 | $-0.29 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9513 | 2139 | 2068 | 24 | 98.89c | $-222.37 | $-0.11 | needs ~893 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6282 | 795 | 759 | 3 | 99.71c | $-95.22 | $-0.12 | needs ~1707 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9354 | 451 | 429 | 3 | 99.05c | $+97.37 | $+0.22 | needs ~283 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3760 | 3737 | 3685 | 266 | 93.00c | $-2059.93 | $-0.60 | needs ~600 more bets with no loss |

