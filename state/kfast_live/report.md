# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22361 coin-windows from 2026-11-10T10:30 to 2026-12-27T19:00 UTC (2751 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **326 of 22361** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15304 | 1068 | 1040 | 4 | 99.68c | $-18.40 | $-0.18 | needs ~2787 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12192 | 192 | 189 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2594 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15304 | 509 | 498 | 5 | 99.25c | $-14.05 | $-0.28 | needs ~785 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18769 | 3798 | 3755 | 36 | 98.91c | $+9.83 | $+0.03 | needs ~777 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12006 | 1442 | 1414 | 4 | 99.69c | $-11.96 | $-0.08 | needs ~2592 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18428 | 809 | 796 | 5 | 99.28c | $-1.63 | $-0.02 | needs ~721 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7456 | 7416 | 7374 | 535 | 92.76c | $-329.44 | $-0.48 | needs ~886 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15304 | 1068 | 1010 | 4 | 99.69c | $-109.66 | $-0.11 | needs ~1752 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12192 | 192 | 183 | 0 | 99.82c | $+30.08 | $+0.16 | needs ~1224 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15304 | 509 | 455 | 5 | 99.25c | $-154.40 | $-0.33 | needs ~764 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18769 | 3798 | 3647 | 36 | 98.93c | $+100.69 | $+0.03 | needs ~698 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12006 | 1442 | 1377 | 4 | 99.70c | $-15.29 | $-0.01 | needs ~1457 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18428 | 809 | 778 | 5 | 99.29c | $+29.41 | $+0.04 | needs ~572 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7456 | 7416 | 7312 | 535 | 92.88c | $-3950.79 | $-0.58 | needs ~959 more bets with no loss |

