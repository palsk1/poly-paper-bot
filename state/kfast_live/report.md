# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15818 coin-windows from 2026-11-10T10:30 to 2026-12-16T04:45 UTC (2024 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **226 of 15818** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11037 | 750 | 726 | 3 | 99.67c | $-14.15 | $-0.19 | needs ~2317 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8913 | 132 | 129 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2100 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11037 | 382 | 372 | 4 | 99.25c | $-13.10 | $-0.35 | needs ~734 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13387 | 2816 | 2784 | 26 | 98.88c | $+21.23 | $+0.08 | needs ~539 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8770 | 1004 | 981 | 3 | 99.71c | $-12.48 | $-0.13 | needs ~2742 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13171 | 571 | 561 | 3 | 99.14c | $+11.54 | $+0.21 | needs ~333 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5221 | 5194 | 5159 | 374 | 92.70c | $-199.98 | $-0.42 | needs ~627 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11037 | 750 | 706 | 3 | 99.68c | $-90.12 | $-0.13 | needs ~1528 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8913 | 132 | 126 | 0 | 99.80c | $+22.94 | $+0.18 | needs ~1143 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11037 | 382 | 340 | 4 | 99.25c | $-142.34 | $-0.40 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13387 | 2816 | 2706 | 26 | 98.91c | $+197.27 | $+0.07 | needs ~502 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8770 | 1004 | 954 | 3 | 99.72c | $-52.88 | $-0.05 | needs ~1610 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13171 | 571 | 544 | 3 | 99.15c | $+145.62 | $+0.26 | needs ~259 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5221 | 5194 | 5116 | 374 | 92.84c | $-2558.34 | $-0.53 | needs ~695 more bets with no loss |

