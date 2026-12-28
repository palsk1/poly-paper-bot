# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22586 coin-windows from 2026-11-10T10:30 to 2026-12-28T06:00 UTC (2776 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **327 of 22586** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15477 | 1083 | 1055 | 4 | 99.69c | $-18.10 | $-0.17 | needs ~2773 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12329 | 193 | 190 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2608 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15477 | 517 | 506 | 5 | 99.25c | $-13.59 | $-0.27 | needs ~781 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18968 | 3831 | 3788 | 36 | 98.91c | $+11.41 | $+0.03 | needs ~765 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12143 | 1459 | 1431 | 4 | 99.70c | $-11.84 | $-0.08 | needs ~2606 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18622 | 815 | 802 | 5 | 99.28c | $-1.57 | $-0.02 | needs ~725 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7515 | 7474 | 7431 | 542 | 92.77c | $-367.09 | $-0.53 | needs ~945 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15477 | 1083 | 1025 | 4 | 99.69c | $-105.60 | $-0.10 | needs ~1739 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12329 | 193 | 184 | 0 | 99.82c | $+30.17 | $+0.16 | needs ~1227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15477 | 517 | 462 | 5 | 99.25c | $-149.94 | $-0.31 | needs ~760 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18968 | 3831 | 3680 | 36 | 98.94c | $+117.33 | $+0.03 | needs ~685 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12143 | 1459 | 1394 | 4 | 99.70c | $-12.76 | $-0.01 | needs ~1457 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18622 | 815 | 784 | 5 | 99.30c | $+30.41 | $+0.04 | needs ~574 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7515 | 7474 | 7369 | 542 | 92.89c | $-4326.87 | $-0.63 | needs ~1018 more bets with no loss |

