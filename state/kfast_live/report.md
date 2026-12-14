# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15566 coin-windows from 2026-11-10T10:30 to 2026-12-14T15:45 UTC (1996 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **219 of 15566** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10869 | 745 | 721 | 3 | 99.67c | $-14.18 | $-0.20 | needs ~2307 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8785 | 131 | 128 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2083 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10869 | 379 | 369 | 4 | 99.25c | $-13.25 | $-0.36 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13183 | 2784 | 2752 | 26 | 98.89c | $+16.40 | $+0.06 | needs ~591 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8639 | 992 | 969 | 3 | 99.71c | $-12.53 | $-0.13 | needs ~2719 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12966 | 561 | 551 | 3 | 99.15c | $+10.42 | $+0.19 | needs ~351 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5136 | 5110 | 5076 | 368 | 92.73c | $-211.46 | $-0.45 | needs ~645 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10869 | 745 | 701 | 3 | 99.68c | $-90.84 | $-0.13 | needs ~1525 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8785 | 131 | 125 | 0 | 99.80c | $+22.85 | $+0.18 | needs ~1139 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10869 | 379 | 337 | 4 | 99.25c | $-143.84 | $-0.41 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13183 | 2784 | 2675 | 26 | 98.92c | $+150.45 | $+0.06 | needs ~551 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8639 | 992 | 944 | 3 | 99.72c | $-54.24 | $-0.06 | needs ~1608 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12966 | 561 | 535 | 3 | 99.16c | $+133.79 | $+0.25 | needs ~277 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5136 | 5110 | 5034 | 368 | 92.87c | $-2657.86 | $-0.56 | needs ~712 more bets with no loss |

