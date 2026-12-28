# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22766 coin-windows from 2026-11-10T10:30 to 2026-12-28T12:45 UTC (2796 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **328 of 22766** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15598 | 1090 | 1062 | 4 | 99.69c | $-18.09 | $-0.17 | needs ~2790 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12432 | 195 | 192 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2636 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15598 | 521 | 510 | 5 | 99.26c | $-13.39 | $-0.26 | needs ~780 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19121 | 3853 | 3810 | 36 | 98.91c | $+13.14 | $+0.03 | needs ~748 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12241 | 1466 | 1438 | 4 | 99.70c | $-11.77 | $-0.08 | needs ~2609 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18770 | 819 | 806 | 5 | 99.28c | $-1.55 | $-0.02 | needs ~728 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7569 | 7528 | 7485 | 545 | 92.78c | $-369.50 | $-0.53 | needs ~951 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15598 | 1090 | 1032 | 4 | 99.69c | $-104.88 | $-0.10 | needs ~1744 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12432 | 195 | 186 | 0 | 99.82c | $+30.35 | $+0.16 | needs ~1231 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15598 | 521 | 466 | 5 | 99.25c | $-147.94 | $-0.31 | needs ~759 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19121 | 3853 | 3701 | 36 | 98.94c | $+135.41 | $+0.04 | needs ~667 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12241 | 1466 | 1401 | 4 | 99.70c | $-11.50 | $-0.01 | needs ~1455 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18770 | 819 | 788 | 5 | 99.30c | $+30.90 | $+0.04 | needs ~575 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7569 | 7528 | 7423 | 545 | 92.90c | $-4351.67 | $-0.63 | needs ~1025 more bets with no loss |

