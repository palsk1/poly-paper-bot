# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23585 coin-windows from 2026-11-10T10:30 to 2026-12-29T21:30 UTC (2887 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **346 of 23585** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16104 | 1120 | 1092 | 4 | 99.69c | $-17.62 | $-0.16 | needs ~2786 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12816 | 199 | 196 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2691 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16104 | 532 | 521 | 5 | 99.26c | $-12.72 | $-0.24 | needs ~773 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19769 | 3968 | 3925 | 38 | 98.91c | $+6.15 | $+0.02 | needs ~837 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12610 | 1504 | 1476 | 4 | 99.70c | $-11.57 | $-0.08 | needs ~2649 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19412 | 849 | 836 | 5 | 99.30c | $-1.36 | $-0.02 | needs ~749 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7866 | 7822 | 7778 | 572 | 92.76c | $-427.23 | $-0.59 | needs ~1043 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16104 | 1120 | 1060 | 4 | 99.69c | $-98.09 | $-0.09 | needs ~1727 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12816 | 199 | 188 | 0 | 99.82c | $+30.60 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16104 | 532 | 476 | 5 | 99.26c | $-141.46 | $-0.29 | needs ~752 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19769 | 3968 | 3813 | 38 | 98.93c | $+67.08 | $+0.02 | needs ~750 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12610 | 1504 | 1439 | 4 | 99.71c | $-6.33 | $-0.00 | needs ~1455 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19412 | 849 | 818 | 5 | 99.32c | $+35.14 | $+0.04 | needs ~586 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7866 | 7822 | 7711 | 572 | 92.88c | $-4940.61 | $-0.68 | needs ~1116 more bets with no loss |

