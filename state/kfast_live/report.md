# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9176 coin-windows from 2026-11-10T10:30 to 2026-11-29T03:15 UTC (1286 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **156 of 9176** windows. Reading the Kalshi book takes about 140 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6426 | 497 | 482 | 2 | 99.63c | $-7.63 | $-0.16 | needs ~1579 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5228 | 90 | 88 | 0 | 99.80c | $+0.88 | $+0.10 | needs ~2218 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6426 | 259 | 249 | 3 | 99.19c | $-10.45 | $-0.42 | needs ~605 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7792 | 1784 | 1767 | 24 | 98.82c | $-51.14 | $-0.29 | needs ~1174 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5155 | 655 | 638 | 3 | 99.71c | $-18.48 | $-0.29 | needs ~3053 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7676 | 376 | 369 | 3 | 98.95c | $+4.32 | $+0.12 | needs ~342 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3104 | 3087 | 3068 | 215 | 92.83c | $-83.92 | $-0.29 | needs ~394 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6426 | 497 | 469 | 2 | 99.64c | $-42.70 | $-0.09 | needs ~1112 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5228 | 90 | 85 | 0 | 99.81c | $+15.16 | $+0.18 | needs ~1217 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6426 | 259 | 225 | 3 | 99.18c | $-113.36 | $-0.49 | needs ~583 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7792 | 1784 | 1725 | 24 | 98.85c | $-516.30 | $-0.30 | needs ~1141 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5155 | 655 | 626 | 3 | 99.72c | $-137.45 | $-0.22 | needs ~1941 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7676 | 376 | 361 | 3 | 98.97c | $+62.88 | $+0.17 | needs ~297 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3104 | 3087 | 3045 | 215 | 92.97c | $-1128.12 | $-0.40 | needs ~432 more bets with no loss |

