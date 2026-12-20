# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18063 coin-windows from 2026-11-10T10:30 to 2026-12-20T20:30 UTC (2274 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **258 of 18063** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12487 | 843 | 818 | 5 | 99.68c | $-32.88 | $-0.40 | needs ~3598 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10026 | 143 | 140 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2242 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12487 | 424 | 414 | 6 | 99.27c | $-30.64 | $-0.74 | needs ~1074 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15234 | 3152 | 3114 | 33 | 98.89c | $-17.99 | $-0.06 | needs ~1013 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9849 | 1114 | 1089 | 4 | 99.72c | $-20.62 | $-0.19 | needs ~3383 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14966 | 626 | 614 | 4 | 99.15c | $+4.68 | $+0.08 | needs ~476 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5975 | 5943 | 5904 | 440 | 92.62c | $-303.92 | $-0.55 | needs ~797 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12487 | 843 | 791 | 5 | 99.69c | $-270.73 | $-0.34 | needs ~2407 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10026 | 143 | 135 | 0 | 99.81c | $+23.94 | $+0.18 | needs ~1168 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12487 | 424 | 379 | 6 | 99.26c | $-318.34 | $-0.81 | needs ~1048 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15234 | 3152 | 3026 | 33 | 98.92c | $-190.37 | $-0.06 | needs ~958 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9849 | 1114 | 1053 | 4 | 99.72c | $-127.05 | $-0.12 | needs ~2023 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14966 | 626 | 596 | 4 | 99.17c | $+78.45 | $+0.13 | needs ~387 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5975 | 5943 | 5850 | 440 | 92.76c | $-3657.95 | $-0.67 | needs ~866 more bets with no loss |

