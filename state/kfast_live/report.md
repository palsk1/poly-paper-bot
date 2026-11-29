# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9482 coin-windows from 2026-11-10T10:30 to 2026-11-29T14:45 UTC (1320 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **163 of 9482** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6641 | 521 | 505 | 2 | 99.63c | $-6.97 | $-0.14 | needs ~1548 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5401 | 94 | 92 | 0 | 99.79c | $+1.04 | $+0.11 | needs ~1947 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6641 | 283 | 273 | 3 | 99.21c | $-9.08 | $-0.33 | needs ~601 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8051 | 1859 | 1841 | 24 | 98.85c | $-47.83 | $-0.26 | needs ~1171 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5333 | 692 | 675 | 3 | 99.71c | $-17.69 | $-0.26 | needs ~2978 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7927 | 394 | 386 | 3 | 98.99c | $+4.28 | $+0.11 | needs ~358 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3217 | 3198 | 3178 | 227 | 92.79c | $-118.25 | $-0.40 | needs ~450 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6641 | 521 | 491 | 2 | 99.64c | $-34.87 | $-0.07 | needs ~1084 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5401 | 94 | 89 | 0 | 99.79c | $+17.00 | $+0.19 | needs ~1125 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6641 | 283 | 248 | 3 | 99.20c | $-99.79 | $-0.39 | needs ~579 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8051 | 1859 | 1798 | 24 | 98.88c | $-481.36 | $-0.27 | needs ~1133 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5333 | 692 | 662 | 3 | 99.72c | $-127.36 | $-0.19 | needs ~1892 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7927 | 394 | 377 | 3 | 99.01c | $+63.67 | $+0.17 | needs ~309 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3217 | 3198 | 3152 | 227 | 92.93c | $-1488.55 | $-0.50 | needs ~489 more bets with no loss |

