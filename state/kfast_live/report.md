# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11066 coin-windows from 2026-11-10T10:30 to 2026-12-04T10:45 UTC (1496 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11066** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7762 | 598 | 581 | 2 | 99.65c | $-5.70 | $-0.10 | needs ~1570 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6313 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7762 | 307 | 297 | 3 | 99.21c | $-7.28 | $-0.24 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9413 | 2126 | 2104 | 24 | 98.85c | $-21.36 | $-0.10 | needs ~918 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6219 | 787 | 769 | 3 | 99.70c | $-15.22 | $-0.20 | needs ~2693 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9255 | 450 | 441 | 3 | 99.03c | $+7.54 | $+0.17 | needs ~335 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3729 | 3707 | 3686 | 261 | 92.89c | $-149.80 | $-0.44 | needs ~524 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7762 | 598 | 565 | 2 | 99.65c | $-16.55 | $-0.03 | needs ~1064 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6313 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7762 | 307 | 271 | 3 | 99.20c | $-82.19 | $-0.29 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9413 | 2126 | 2055 | 24 | 98.89c | $-225.95 | $-0.11 | needs ~892 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6219 | 787 | 752 | 3 | 99.71c | $-96.07 | $-0.13 | needs ~1701 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9255 | 450 | 429 | 3 | 99.05c | $+97.31 | $+0.22 | needs ~283 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3729 | 3707 | 3656 | 261 | 93.03c | $-1869.59 | $-0.54 | needs ~573 more bets with no loss |

