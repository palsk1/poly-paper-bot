# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25094 coin-windows from 2026-11-10T10:30 to 2027-01-01T02:45 UTC (3055 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **368 of 25094** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17147 | 1162 | 1133 | 4 | 99.69c | $-16.70 | $-0.15 | needs ~2730 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13629 | 203 | 199 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2731 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17147 | 560 | 549 | 5 | 99.26c | $-10.88 | $-0.20 | needs ~750 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21038 | 4131 | 4088 | 40 | 98.90c | $+5.24 | $+0.01 | needs ~860 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13405 | 1561 | 1533 | 4 | 99.71c | $-11.30 | $-0.07 | needs ~2713 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20666 | 887 | 873 | 6 | 99.31c | $-9.86 | $-0.11 | needs ~951 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8278 | 8232 | 8187 | 605 | 92.76c | $-473.51 | $-0.62 | needs ~1121 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17147 | 1162 | 1100 | 4 | 99.69c | $-85.93 | $-0.08 | needs ~1677 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13629 | 203 | 191 | 0 | 99.82c | $+30.95 | $+0.16 | needs ~1240 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17147 | 560 | 502 | 5 | 99.26c | $-123.25 | $-0.24 | needs ~728 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21038 | 4131 | 3966 | 40 | 98.92c | $+61.74 | $+0.02 | needs ~762 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13405 | 1561 | 1493 | 4 | 99.71c | $+1.00 | $+0.00 | needs ~1454 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20666 | 887 | 854 | 6 | 99.32c | $-47.11 | $-0.05 | needs ~760 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8278 | 8232 | 8116 | 605 | 92.87c | $-5427.89 | $-0.71 | needs ~1196 more bets with no loss |

