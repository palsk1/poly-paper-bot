# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17258 coin-windows from 2026-11-10T10:30 to 2026-12-19T02:30 UTC (2184 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **248 of 17258** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11991 | 790 | 766 | 4 | 99.68c | $-23.74 | $-0.31 | needs ~2984 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9655 | 140 | 137 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2211 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11991 | 400 | 390 | 5 | 99.26c | $-22.06 | $-0.56 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14577 | 3004 | 2970 | 30 | 98.88c | $+1.21 | $+0.00 | needs ~780 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9489 | 1053 | 1028 | 3 | 99.71c | $-11.48 | $-0.11 | needs ~2660 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14336 | 598 | 586 | 4 | 99.12c | $+4.45 | $+0.08 | needs ~459 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5677 | 5647 | 5610 | 415 | 92.61c | $-249.50 | $-0.48 | needs ~707 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11991 | 790 | 740 | 4 | 99.69c | $-183.26 | $-0.24 | needs ~1984 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9655 | 140 | 132 | 0 | 99.81c | $+23.58 | $+0.18 | needs ~1162 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11991 | 400 | 355 | 5 | 99.26c | $-232.78 | $-0.63 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14577 | 3004 | 2883 | 30 | 98.91c | $-0.74 | $-0.00 | needs ~733 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9489 | 1053 | 995 | 3 | 99.72c | $-39.79 | $-0.04 | needs ~1543 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14336 | 598 | 569 | 4 | 99.14c | $+73.94 | $+0.13 | needs ~378 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5677 | 5647 | 5558 | 415 | 92.75c | $-3102.20 | $-0.60 | needs ~776 more bets with no loss |

