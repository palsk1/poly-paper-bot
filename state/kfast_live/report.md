# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9635 coin-windows from 2026-11-10T10:30 to 2026-11-29T21:30 UTC (1337 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **167 of 9635** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6750 | 529 | 513 | 2 | 99.64c | $-6.85 | $-0.13 | needs ~1553 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5496 | 97 | 95 | 0 | 99.79c | $+1.04 | $+0.11 | needs ~2011 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6750 | 288 | 278 | 3 | 99.21c | $-8.82 | $-0.31 | needs ~601 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8178 | 1883 | 1865 | 24 | 98.85c | $-45.51 | $-0.25 | needs ~1150 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5429 | 709 | 692 | 3 | 99.71c | $-17.42 | $-0.25 | needs ~2973 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8053 | 402 | 394 | 3 | 99.00c | $+4.65 | $+0.12 | needs ~358 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3268 | 3249 | 3229 | 230 | 92.78c | $-109.60 | $-0.36 | needs ~438 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6750 | 529 | 499 | 2 | 99.64c | $-33.05 | $-0.07 | needs ~1084 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5496 | 97 | 92 | 0 | 99.80c | $+17.27 | $+0.19 | needs ~1143 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6750 | 288 | 253 | 3 | 99.21c | $-97.10 | $-0.37 | needs ~579 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8178 | 1883 | 1821 | 24 | 98.88c | $-458.16 | $-0.25 | needs ~1111 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5429 | 709 | 677 | 3 | 99.72c | $-123.67 | $-0.18 | needs ~1881 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8053 | 402 | 384 | 3 | 99.02c | $+67.62 | $+0.17 | needs ~307 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3268 | 3249 | 3203 | 230 | 92.92c | $-1410.35 | $-0.47 | needs ~478 more bets with no loss |

