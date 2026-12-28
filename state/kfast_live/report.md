# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22631 coin-windows from 2026-11-10T10:30 to 2026-12-28T07:15 UTC (2781 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **327 of 22631** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15509 | 1084 | 1056 | 4 | 99.69c | $-18.10 | $-0.17 | needs ~2776 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12354 | 193 | 190 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2608 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15509 | 519 | 508 | 5 | 99.25c | $-13.49 | $-0.27 | needs ~781 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19008 | 3838 | 3795 | 36 | 98.91c | $+11.60 | $+0.03 | needs ~764 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12168 | 1461 | 1433 | 4 | 99.70c | $-11.83 | $-0.08 | needs ~2609 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18660 | 815 | 802 | 5 | 99.28c | $-1.57 | $-0.02 | needs ~725 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7528 | 7487 | 7444 | 544 | 92.77c | $-377.77 | $-0.54 | needs ~961 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15509 | 1084 | 1026 | 4 | 99.69c | $-105.51 | $-0.10 | needs ~1740 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12354 | 193 | 184 | 0 | 99.82c | $+30.17 | $+0.16 | needs ~1227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15509 | 519 | 464 | 5 | 99.25c | $-148.94 | $-0.31 | needs ~759 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19008 | 3838 | 3687 | 36 | 98.94c | $+119.38 | $+0.03 | needs ~684 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12168 | 1461 | 1396 | 4 | 99.70c | $-12.49 | $-0.01 | needs ~1457 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18660 | 815 | 784 | 5 | 99.30c | $+30.41 | $+0.04 | needs ~574 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7528 | 7487 | 7382 | 544 | 92.89c | $-4433.16 | $-0.64 | needs ~1035 more bets with no loss |

