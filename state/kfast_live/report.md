# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25022 coin-windows from 2026-11-10T10:30 to 2027-01-01T00:45 UTC (3047 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **368 of 25022** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17105 | 1160 | 1132 | 4 | 99.69c | $-16.87 | $-0.15 | needs ~2757 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13596 | 202 | 199 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2713 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17105 | 559 | 548 | 5 | 99.26c | $-11.06 | $-0.20 | needs ~755 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20979 | 4118 | 4075 | 40 | 98.90c | $+3.94 | $+0.01 | needs ~873 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13373 | 1559 | 1531 | 4 | 99.71c | $-11.30 | $-0.07 | needs ~2709 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20608 | 881 | 867 | 6 | 99.31c | $-9.94 | $-0.11 | needs ~947 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8253 | 8207 | 8163 | 601 | 92.75c | $-447.27 | $-0.59 | needs ~1082 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17105 | 1160 | 1099 | 4 | 99.70c | $-87.78 | $-0.08 | needs ~1693 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13596 | 202 | 191 | 0 | 99.82c | $+30.96 | $+0.16 | needs ~1240 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17105 | 559 | 501 | 5 | 99.26c | $-125.11 | $-0.24 | needs ~733 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20979 | 4118 | 3953 | 40 | 98.92c | $+48.52 | $+0.01 | needs ~775 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13373 | 1559 | 1492 | 4 | 99.71c | $+0.90 | $+0.00 | needs ~1455 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20608 | 881 | 848 | 6 | 99.32c | $-48.39 | $-0.06 | needs ~759 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8253 | 8207 | 8092 | 601 | 92.87c | $-5164.31 | $-0.68 | needs ~1156 more bets with no loss |

