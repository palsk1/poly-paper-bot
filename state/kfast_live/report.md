# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9680 coin-windows from 2026-11-10T10:30 to 2026-11-29T22:45 UTC (1342 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **167 of 9680** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6788 | 532 | 516 | 2 | 99.64c | $-6.83 | $-0.13 | needs ~1559 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5525 | 97 | 95 | 0 | 99.79c | $+1.04 | $+0.11 | needs ~2011 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6788 | 288 | 278 | 3 | 99.21c | $-8.82 | $-0.31 | needs ~601 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8221 | 1890 | 1871 | 24 | 98.85c | $-45.31 | $-0.24 | needs ~1150 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5458 | 713 | 696 | 3 | 99.71c | $-17.35 | $-0.25 | needs ~2969 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8096 | 402 | 394 | 3 | 99.00c | $+4.65 | $+0.12 | needs ~358 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3276 | 3257 | 3237 | 230 | 92.80c | $-109.35 | $-0.36 | needs ~439 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6788 | 532 | 502 | 2 | 99.64c | $-32.60 | $-0.06 | needs ~1087 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5525 | 97 | 92 | 0 | 99.80c | $+17.27 | $+0.19 | needs ~1143 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6788 | 288 | 253 | 3 | 99.21c | $-97.10 | $-0.37 | needs ~579 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8221 | 1890 | 1827 | 24 | 98.88c | $-455.85 | $-0.25 | needs ~1110 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5458 | 713 | 680 | 3 | 99.72c | $-122.82 | $-0.18 | needs ~1876 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8096 | 402 | 384 | 3 | 99.02c | $+67.62 | $+0.17 | needs ~307 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3276 | 3257 | 3211 | 230 | 92.93c | $-1407.33 | $-0.47 | needs ~479 more bets with no loss |

