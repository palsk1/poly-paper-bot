# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17123 coin-windows from 2026-11-10T10:30 to 2026-12-18T21:00 UTC (2169 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **244 of 17123** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11889 | 784 | 760 | 4 | 99.68c | $-23.77 | $-0.31 | needs ~2967 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9576 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11889 | 394 | 384 | 5 | 99.26c | $-22.36 | $-0.58 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14461 | 2991 | 2957 | 30 | 98.87c | $+0.70 | $+0.00 | needs ~783 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9414 | 1046 | 1022 | 3 | 99.71c | $-11.69 | $-0.11 | needs ~2688 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14215 | 596 | 584 | 4 | 99.12c | $+4.39 | $+0.08 | needs ~459 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5644 | 5614 | 5577 | 407 | 92.64c | $-212.29 | $-0.41 | needs ~654 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11889 | 784 | 736 | 4 | 99.69c | $-183.87 | $-0.25 | needs ~1980 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9576 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11889 | 394 | 349 | 5 | 99.25c | $-235.78 | $-0.65 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14461 | 2991 | 2871 | 30 | 98.90c | $-6.38 | $-0.00 | needs ~736 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9414 | 1046 | 989 | 3 | 99.72c | $-42.19 | $-0.04 | needs ~1559 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14215 | 596 | 567 | 4 | 99.14c | $+73.22 | $+0.13 | needs ~378 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5644 | 5614 | 5527 | 407 | 92.78c | $-2723.63 | $-0.53 | needs ~723 more bets with no loss |

