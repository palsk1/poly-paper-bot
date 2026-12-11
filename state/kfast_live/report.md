# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14414 coin-windows from 2026-11-10T10:30 to 2026-12-11T10:15 UTC (1868 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **201 of 14414** windows. Reading the Kalshi book takes about 146 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10108 | 683 | 663 | 2 | 99.67c | $-5.04 | $-0.08 | needs ~1681 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8171 | 109 | 107 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2220 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10108 | 350 | 340 | 3 | 99.24c | $-5.04 | $-0.15 | needs ~570 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12246 | 2585 | 2557 | 24 | 98.92c | $+9.73 | $+0.04 | needs ~654 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8035 | 915 | 893 | 3 | 99.72c | $-14.40 | $-0.16 | needs ~2914 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12051 | 511 | 501 | 3 | 99.11c | $+8.42 | $+0.17 | needs ~362 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4713 | 4687 | 4657 | 333 | 92.79c | $-172.17 | $-0.40 | needs ~579 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10108 | 683 | 645 | 2 | 99.67c | $-3.55 | $-0.01 | needs ~1088 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8171 | 109 | 104 | 0 | 99.81c | $+18.53 | $+0.18 | needs ~1196 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10108 | 350 | 310 | 3 | 99.24c | $-61.20 | $-0.19 | needs ~551 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12246 | 2585 | 2492 | 24 | 98.95c | $+83.68 | $+0.03 | needs ~621 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8035 | 915 | 869 | 3 | 99.72c | $-77.77 | $-0.09 | needs ~1732 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12051 | 511 | 486 | 3 | 99.13c | $+110.80 | $+0.23 | needs ~293 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4713 | 4687 | 4620 | 333 | 92.93c | $-2229.25 | $-0.51 | needs ~643 more bets with no loss |

