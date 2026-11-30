# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9842 coin-windows from 2026-11-10T10:30 to 2026-11-30T04:00 UTC (1360 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **167 of 9842** windows. Reading the Kalshi book takes about 142 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6914 | 543 | 527 | 2 | 99.64c | $-6.80 | $-0.13 | needs ~1588 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5626 | 98 | 96 | 0 | 99.79c | $+1.04 | $+0.11 | needs ~2032 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6914 | 290 | 280 | 3 | 99.22c | $-8.72 | $-0.31 | needs ~601 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8365 | 1920 | 1901 | 24 | 98.85c | $-41.25 | $-0.22 | needs ~1105 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5553 | 725 | 708 | 3 | 99.71c | $-17.05 | $-0.24 | needs ~2933 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8237 | 410 | 402 | 3 | 99.01c | $+4.94 | $+0.12 | needs ~359 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3323 | 3303 | 3283 | 232 | 92.81c | $-102.07 | $-0.33 | needs ~430 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6914 | 543 | 512 | 2 | 99.65c | $-31.39 | $-0.06 | needs ~1097 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5626 | 98 | 93 | 0 | 99.80c | $+17.36 | $+0.18 | needs ~1149 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6914 | 290 | 255 | 3 | 99.21c | $-96.10 | $-0.36 | needs ~580 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8365 | 1920 | 1857 | 24 | 98.87c | $-415.13 | $-0.22 | needs ~1066 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5553 | 725 | 692 | 3 | 99.72c | $-118.79 | $-0.17 | needs ~1851 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8237 | 410 | 392 | 3 | 99.03c | $+71.10 | $+0.18 | needs ~307 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3323 | 3303 | 3256 | 232 | 92.95c | $-1339.09 | $-0.44 | needs ~471 more bets with no loss |

