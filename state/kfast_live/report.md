# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17168 coin-windows from 2026-11-10T10:30 to 2026-12-18T22:15 UTC (2174 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **245 of 17168** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11924 | 785 | 761 | 4 | 99.68c | $-23.77 | $-0.31 | needs ~2971 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9607 | 138 | 135 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2179 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11924 | 398 | 388 | 5 | 99.26c | $-22.16 | $-0.57 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14499 | 2997 | 2963 | 30 | 98.88c | $+0.81 | $+0.00 | needs ~784 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9445 | 1049 | 1025 | 3 | 99.71c | $-11.66 | $-0.11 | needs ~2689 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14254 | 596 | 584 | 4 | 99.12c | $+4.39 | $+0.08 | needs ~459 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5654 | 5624 | 5587 | 409 | 92.64c | $-222.76 | $-0.43 | needs ~670 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11924 | 785 | 737 | 4 | 99.69c | $-183.78 | $-0.25 | needs ~1982 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9607 | 138 | 131 | 0 | 99.80c | $+23.48 | $+0.18 | needs ~1157 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11924 | 398 | 353 | 5 | 99.25c | $-233.78 | $-0.64 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14499 | 2997 | 2877 | 30 | 98.91c | $-5.20 | $-0.00 | needs ~736 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9445 | 1049 | 992 | 3 | 99.72c | $-41.81 | $-0.04 | needs ~1560 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14254 | 596 | 567 | 4 | 99.14c | $+73.22 | $+0.13 | needs ~378 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5654 | 5624 | 5537 | 409 | 92.78c | $-2829.35 | $-0.55 | needs ~739 more bets with no loss |

