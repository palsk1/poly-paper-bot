# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11579 coin-windows from 2026-11-10T10:30 to 2026-12-05T05:30 UTC (1553 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11579** windows. Reading the Kalshi book takes about 146 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8151 | 609 | 590 | 2 | 99.65c | $-5.69 | $-0.10 | needs ~1591 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6620 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8151 | 314 | 304 | 3 | 99.22c | $-6.93 | $-0.23 | needs ~577 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9864 | 2186 | 2164 | 24 | 98.87c | $-19.07 | $-0.09 | needs ~912 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6521 | 807 | 789 | 3 | 99.71c | $-15.19 | $-0.19 | needs ~2757 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9703 | 456 | 447 | 3 | 99.04c | $+7.57 | $+0.17 | needs ~339 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3849 | 3826 | 3801 | 270 | 92.87c | $-153.08 | $-0.43 | needs ~528 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8151 | 609 | 574 | 2 | 99.66c | $-15.56 | $-0.03 | needs ~1070 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6620 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8151 | 314 | 278 | 3 | 99.21c | $-78.69 | $-0.27 | needs ~558 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9864 | 2186 | 2113 | 24 | 98.90c | $-202.42 | $-0.10 | needs ~885 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6521 | 807 | 770 | 3 | 99.71c | $-94.06 | $-0.12 | needs ~1720 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9703 | 456 | 434 | 3 | 99.06c | $+98.09 | $+0.22 | needs ~285 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3849 | 3826 | 3771 | 270 | 93.01c | $-1919.07 | $-0.54 | needs ~579 more bets with no loss |

