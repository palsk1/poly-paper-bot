# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 13910 coin-windows from 2026-11-10T10:30 to 2026-12-09T15:30 UTC (1812 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **194 of 13910** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9791 | 664 | 644 | 2 | 99.66c | $-5.21 | $-0.08 | needs ~1659 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7936 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9791 | 345 | 335 | 3 | 99.24c | $-5.29 | $-0.16 | needs ~571 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11834 | 2501 | 2475 | 24 | 98.91c | $+2.15 | $+0.01 | needs ~732 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7802 | 896 | 876 | 3 | 99.72c | $-14.70 | $-0.17 | needs ~2933 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11647 | 498 | 489 | 3 | 99.11c | $+7.82 | $+0.16 | needs ~366 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4531 | 4505 | 4477 | 321 | 92.76c | $-164.53 | $-0.39 | needs ~561 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9791 | 664 | 626 | 2 | 99.67c | $-6.75 | $-0.01 | needs ~1084 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7936 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9791 | 345 | 305 | 3 | 99.23c | $-63.74 | $-0.20 | needs ~552 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11834 | 2501 | 2414 | 24 | 98.95c | $+8.17 | $+0.00 | needs ~701 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7802 | 896 | 852 | 3 | 99.72c | $-82.32 | $-0.10 | needs ~1755 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11647 | 498 | 474 | 3 | 99.12c | $+103.80 | $+0.22 | needs ~300 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4531 | 4505 | 4441 | 321 | 92.91c | $-2131.97 | $-0.51 | needs ~623 more bets with no loss |

