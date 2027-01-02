# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25985 coin-windows from 2026-11-10T10:30 to 2027-01-02T11:45 UTC (3154 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **380 of 25985** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 217 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17756 | 1191 | 1162 | 4 | 99.68c | $-15.45 | $-0.13 | needs ~2599 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14107 | 211 | 208 | 0 | 99.80c | $+2.10 | $+0.10 | needs ~2067 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17756 | 584 | 573 | 5 | 99.25c | $-8.82 | $-0.15 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21799 | 4234 | 4190 | 40 | 98.90c | $+13.65 | $+0.03 | needs ~778 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13868 | 1608 | 1580 | 4 | 99.71c | $-10.85 | $-0.07 | needs ~2729 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21425 | 913 | 899 | 6 | 99.31c | $-8.27 | $-0.09 | needs ~921 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8522 | 8476 | 8431 | 616 | 92.75c | $-413.95 | $-0.53 | needs ~1037 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17756 | 1191 | 1129 | 4 | 99.69c | $-71.46 | $-0.06 | needs ~1594 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14107 | 211 | 200 | 0 | 99.80c | $+36.99 | $+0.18 | needs ~1052 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17756 | 584 | 526 | 5 | 99.25c | $-102.47 | $-0.19 | needs ~693 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21799 | 4234 | 4066 | 40 | 98.93c | $+148.17 | $+0.04 | needs ~677 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13868 | 1608 | 1540 | 4 | 99.71c | $+9.26 | $+0.01 | needs ~1440 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21425 | 913 | 880 | 6 | 99.32c | $-29.39 | $-0.03 | needs ~731 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8522 | 8476 | 8360 | 616 | 92.87c | $-4846.33 | $-0.62 | needs ~1114 more bets with no loss |

