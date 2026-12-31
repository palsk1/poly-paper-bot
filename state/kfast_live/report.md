# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24779 coin-windows from 2026-11-10T10:30 to 2026-12-31T17:15 UTC (3020 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **364 of 24779** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16938 | 1149 | 1121 | 4 | 99.69c | $-17.31 | $-0.15 | needs ~2805 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13467 | 201 | 198 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2700 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16938 | 553 | 542 | 5 | 99.27c | $-11.63 | $-0.21 | needs ~766 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20785 | 4090 | 4047 | 40 | 98.90c | $-0.90 | $-0.00 | needs ~927 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13250 | 1545 | 1517 | 4 | 99.70c | $-11.38 | $-0.08 | needs ~2696 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20415 | 874 | 860 | 6 | 99.30c | $-10.04 | $-0.12 | needs ~943 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8174 | 8128 | 8084 | 597 | 92.77c | $-471.11 | $-0.62 | needs ~1117 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16938 | 1149 | 1088 | 4 | 99.70c | $-92.95 | $-0.08 | needs ~1724 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13467 | 201 | 190 | 0 | 99.82c | $+30.87 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16938 | 553 | 495 | 5 | 99.26c | $-130.92 | $-0.26 | needs ~744 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20785 | 4090 | 3928 | 40 | 98.93c | $-0.69 | $-0.00 | needs ~831 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13250 | 1545 | 1478 | 4 | 99.71c | $-1.09 | $-0.00 | needs ~1456 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20415 | 874 | 841 | 6 | 99.32c | $-49.90 | $-0.06 | needs ~757 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8174 | 8128 | 8013 | 597 | 92.88c | $-5401.33 | $-0.72 | needs ~1192 more bets with no loss |

