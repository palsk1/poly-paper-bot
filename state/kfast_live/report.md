# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9329 coin-windows from 2026-11-10T10:30 to 2026-11-29T08:15 UTC (1303 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **162 of 9329** windows. Reading the Kalshi book takes about 142 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6534 | 516 | 500 | 2 | 99.63c | $-7.03 | $-0.14 | needs ~1542 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5314 | 94 | 92 | 0 | 99.79c | $+1.04 | $+0.11 | needs ~1947 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6534 | 281 | 271 | 3 | 99.21c | $-9.18 | $-0.34 | needs ~601 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7919 | 1827 | 1809 | 24 | 98.84c | $-49.40 | $-0.28 | needs ~1175 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5245 | 678 | 661 | 3 | 99.71c | $-17.85 | $-0.27 | needs ~2964 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7799 | 390 | 382 | 3 | 98.98c | $+4.25 | $+0.11 | needs ~355 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3167 | 3148 | 3128 | 223 | 92.80c | $-114.72 | $-0.39 | needs ~443 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6534 | 516 | 486 | 2 | 99.64c | $-35.86 | $-0.07 | needs ~1083 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5314 | 94 | 89 | 0 | 99.79c | $+17.00 | $+0.19 | needs ~1125 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6534 | 281 | 246 | 3 | 99.20c | $-100.79 | $-0.40 | needs ~579 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7919 | 1827 | 1767 | 24 | 98.87c | $-497.69 | $-0.28 | needs ~1139 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5245 | 678 | 648 | 3 | 99.72c | $-130.09 | $-0.20 | needs ~1892 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7799 | 390 | 374 | 3 | 99.00c | $+63.09 | $+0.17 | needs ~307 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3167 | 3148 | 3103 | 223 | 92.94c | $-1443.38 | $-0.50 | needs ~480 more bets with no loss |

