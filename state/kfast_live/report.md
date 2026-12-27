# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22316 coin-windows from 2026-11-10T10:30 to 2026-12-27T17:45 UTC (2746 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **324 of 22316** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15275 | 1064 | 1036 | 4 | 99.68c | $-18.49 | $-0.18 | needs ~2792 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12172 | 190 | 187 | 0 | 99.82c | $+1.53 | $+0.08 | needs ~2621 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15275 | 507 | 496 | 5 | 99.25c | $-14.14 | $-0.28 | needs ~786 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18733 | 3791 | 3748 | 36 | 98.91c | $+8.92 | $+0.02 | needs ~787 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11987 | 1441 | 1413 | 4 | 99.69c | $-11.96 | $-0.08 | needs ~2591 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18392 | 804 | 791 | 5 | 99.27c | $-1.66 | $-0.02 | needs ~717 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7441 | 7401 | 7359 | 534 | 92.76c | $-329.69 | $-0.48 | needs ~886 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15275 | 1064 | 1006 | 4 | 99.69c | $-110.82 | $-0.11 | needs ~1757 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12172 | 190 | 181 | 0 | 99.82c | $+29.63 | $+0.16 | needs ~1232 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15275 | 507 | 454 | 5 | 99.25c | $-155.27 | $-0.33 | needs ~764 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18733 | 3791 | 3640 | 36 | 98.93c | $+91.63 | $+0.03 | needs ~708 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11987 | 1441 | 1376 | 4 | 99.70c | $-15.38 | $-0.01 | needs ~1457 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18392 | 804 | 773 | 5 | 99.29c | $+28.69 | $+0.04 | needs ~570 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7441 | 7401 | 7297 | 534 | 92.88c | $-3952.36 | $-0.58 | needs ~959 more bets with no loss |

