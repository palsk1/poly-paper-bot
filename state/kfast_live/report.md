# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11921 coin-windows from 2026-11-10T10:30 to 2026-12-05T20:15 UTC (1591 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **178 of 11921** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8411 | 620 | 601 | 2 | 99.65c | $-5.64 | $-0.09 | needs ~1613 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6832 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8411 | 324 | 314 | 3 | 99.22c | $-6.43 | $-0.20 | needs ~577 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10166 | 2240 | 2215 | 24 | 98.89c | $-17.07 | $-0.08 | needs ~903 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6725 | 830 | 812 | 3 | 99.71c | $-15.08 | $-0.19 | needs ~2810 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9997 | 462 | 453 | 3 | 99.05c | $+7.58 | $+0.17 | needs ~343 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3937 | 3914 | 3889 | 278 | 92.86c | $-170.69 | $-0.47 | needs ~558 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8411 | 620 | 584 | 2 | 99.66c | $-14.20 | $-0.02 | needs ~1076 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6832 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8411 | 324 | 287 | 3 | 99.22c | $-73.97 | $-0.25 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10166 | 2240 | 2164 | 24 | 98.92c | $-182.27 | $-0.08 | needs ~875 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6725 | 830 | 792 | 3 | 99.72c | $-91.14 | $-0.11 | needs ~1732 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9997 | 462 | 440 | 3 | 99.07c | $+98.72 | $+0.22 | needs ~288 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3937 | 3914 | 3858 | 278 | 93.00c | $-2108.76 | $-0.58 | needs ~611 more bets with no loss |

