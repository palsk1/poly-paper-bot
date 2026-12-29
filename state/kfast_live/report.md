# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23243 coin-windows from 2026-11-10T10:30 to 2026-12-29T08:00 UTC (2849 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **338 of 23243** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15907 | 1105 | 1077 | 4 | 99.69c | $-17.80 | $-0.17 | needs ~2778 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12675 | 197 | 194 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2663 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15907 | 528 | 517 | 5 | 99.26c | $-12.96 | $-0.25 | needs ~776 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19508 | 3920 | 3877 | 38 | 98.90c | $+1.88 | $+0.00 | needs ~879 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12473 | 1490 | 1462 | 4 | 99.70c | $-11.63 | $-0.08 | needs ~2633 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19154 | 841 | 828 | 5 | 99.30c | $-1.43 | $-0.02 | needs ~744 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7726 | 7684 | 7641 | 561 | 92.77c | $-415.73 | $-0.58 | needs ~1024 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15907 | 1105 | 1046 | 4 | 99.69c | $-100.99 | $-0.10 | needs ~1731 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12675 | 197 | 187 | 0 | 99.82c | $+30.49 | $+0.16 | needs ~1235 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15907 | 528 | 472 | 5 | 99.25c | $-143.89 | $-0.29 | needs ~754 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19508 | 3920 | 3766 | 38 | 98.93c | $+23.56 | $+0.01 | needs ~794 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12473 | 1490 | 1425 | 4 | 99.70c | $-8.13 | $-0.01 | needs ~1454 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19154 | 841 | 810 | 5 | 99.31c | $+33.90 | $+0.04 | needs ~584 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7726 | 7684 | 7577 | 561 | 92.89c | $-4818.11 | $-0.68 | needs ~1098 more bets with no loss |

