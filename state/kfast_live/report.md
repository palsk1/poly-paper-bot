# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24977 coin-windows from 2026-11-10T10:30 to 2026-12-31T23:30 UTC (3042 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **367 of 24977** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17069 | 1157 | 1129 | 4 | 99.69c | $-17.20 | $-0.15 | needs ~2806 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13571 | 202 | 199 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2713 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17069 | 557 | 546 | 5 | 99.27c | $-11.43 | $-0.21 | needs ~765 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20942 | 4115 | 4072 | 40 | 98.90c | $+3.59 | $+0.01 | needs ~877 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13347 | 1556 | 1528 | 4 | 99.71c | $-11.32 | $-0.07 | needs ~2707 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20572 | 880 | 866 | 6 | 99.31c | $-9.94 | $-0.12 | needs ~946 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8241 | 8195 | 8151 | 599 | 92.75c | $-436.26 | $-0.57 | needs ~1065 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17069 | 1157 | 1096 | 4 | 99.70c | $-91.31 | $-0.08 | needs ~1721 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13571 | 202 | 191 | 0 | 99.82c | $+30.96 | $+0.16 | needs ~1240 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17069 | 557 | 499 | 5 | 99.27c | $-128.87 | $-0.25 | needs ~743 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20942 | 4115 | 3950 | 40 | 98.92c | $+44.81 | $+0.01 | needs ~779 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13347 | 1556 | 1489 | 4 | 99.71c | $+0.45 | $+0.00 | needs ~1455 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20572 | 880 | 847 | 6 | 99.32c | $-48.48 | $-0.06 | needs ~758 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8241 | 8195 | 8080 | 599 | 92.87c | $-5054.34 | $-0.67 | needs ~1139 more bets with no loss |

