# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10328 coin-windows from 2026-11-10T10:30 to 2026-12-01T04:30 UTC (1414 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **170 of 10328** windows. Reading the Kalshi book takes about 139 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7258 | 570 | 553 | 2 | 99.64c | $-6.12 | $-0.11 | needs ~1556 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5911 | 101 | 99 | 0 | 99.79c | $+1.04 | $+0.10 | needs ~2095 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7258 | 300 | 290 | 3 | 99.21c | $-7.90 | $-0.27 | needs ~588 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8793 | 2009 | 1989 | 24 | 98.84c | $-31.19 | $-0.16 | needs ~1003 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5824 | 749 | 732 | 3 | 99.70c | $-15.67 | $-0.21 | needs ~2669 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8649 | 430 | 422 | 3 | 99.04c | $+5.42 | $+0.13 | needs ~366 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3482 | 3461 | 3440 | 243 | 92.90c | $-134.73 | $-0.42 | needs ~491 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7258 | 570 | 538 | 2 | 99.65c | $-22.83 | $-0.04 | needs ~1069 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5911 | 101 | 96 | 0 | 99.80c | $+17.63 | $+0.18 | needs ~1166 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7258 | 300 | 264 | 3 | 99.20c | $-88.21 | $-0.32 | needs ~567 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8793 | 2009 | 1943 | 24 | 98.87c | $-318.53 | $-0.16 | needs ~971 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5824 | 749 | 716 | 3 | 99.70c | $-103.49 | $-0.14 | needs ~1708 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8649 | 430 | 411 | 3 | 99.06c | $+77.23 | $+0.19 | needs ~309 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3482 | 3461 | 3412 | 243 | 93.03c | $-1681.02 | $-0.52 | needs ~535 more bets with no loss |

