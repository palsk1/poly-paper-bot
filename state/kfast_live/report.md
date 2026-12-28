# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22676 coin-windows from 2026-11-10T10:30 to 2026-12-28T10:15 UTC (2786 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **328 of 22676** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15534 | 1087 | 1059 | 4 | 99.69c | $-18.09 | $-0.17 | needs ~2782 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12375 | 195 | 192 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2636 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15534 | 520 | 509 | 5 | 99.25c | $-13.44 | $-0.26 | needs ~781 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19044 | 3844 | 3801 | 36 | 98.91c | $+12.39 | $+0.03 | needs ~755 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12188 | 1464 | 1436 | 4 | 99.70c | $-11.78 | $-0.08 | needs ~2607 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18695 | 817 | 804 | 5 | 99.28c | $-1.55 | $-0.02 | needs ~726 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7544 | 7503 | 7460 | 544 | 92.77c | $-369.95 | $-0.53 | needs ~950 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15534 | 1087 | 1029 | 4 | 99.69c | $-105.15 | $-0.10 | needs ~1742 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12375 | 195 | 186 | 0 | 99.82c | $+30.35 | $+0.16 | needs ~1231 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15534 | 520 | 465 | 5 | 99.25c | $-148.44 | $-0.31 | needs ~759 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19044 | 3844 | 3693 | 36 | 98.94c | $+127.66 | $+0.03 | needs ~675 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12188 | 1464 | 1399 | 4 | 99.70c | $-11.77 | $-0.01 | needs ~1454 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18695 | 817 | 786 | 5 | 99.30c | $+30.72 | $+0.04 | needs ~574 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7544 | 7503 | 7398 | 544 | 92.89c | $-4355.15 | $-0.63 | needs ~1024 more bets with no loss |

