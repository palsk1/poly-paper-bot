# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25067 coin-windows from 2026-11-10T10:30 to 2027-01-01T02:00 UTC (3052 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **368 of 25067** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17129 | 1162 | 1133 | 4 | 99.69c | $-16.70 | $-0.15 | needs ~2730 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13612 | 203 | 199 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2731 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17129 | 560 | 549 | 5 | 99.26c | $-10.88 | $-0.20 | needs ~750 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21014 | 4127 | 4084 | 40 | 98.90c | $+5.15 | $+0.01 | needs ~860 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13388 | 1561 | 1533 | 4 | 99.71c | $-11.30 | $-0.07 | needs ~2713 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20642 | 886 | 872 | 6 | 99.31c | $-9.92 | $-0.11 | needs ~952 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8271 | 8225 | 8180 | 605 | 92.75c | $-473.81 | $-0.62 | needs ~1121 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17129 | 1162 | 1100 | 4 | 99.69c | $-85.93 | $-0.08 | needs ~1677 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13612 | 203 | 191 | 0 | 99.82c | $+30.95 | $+0.16 | needs ~1240 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17129 | 560 | 502 | 5 | 99.26c | $-123.25 | $-0.24 | needs ~728 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21014 | 4127 | 3962 | 40 | 98.92c | $+60.64 | $+0.02 | needs ~762 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13388 | 1561 | 1493 | 4 | 99.71c | $+1.00 | $+0.00 | needs ~1454 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20642 | 886 | 853 | 6 | 99.32c | $-47.76 | $-0.06 | needs ~761 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8271 | 8225 | 8109 | 605 | 92.87c | $-5431.11 | $-0.71 | needs ~1196 more bets with no loss |

