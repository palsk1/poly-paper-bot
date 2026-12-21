# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18365 coin-windows from 2026-11-10T10:30 to 2026-12-21T17:15 UTC (2307 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **260 of 18365** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12700 | 852 | 826 | 4 | 99.69c | $-23.06 | $-0.28 | needs ~3054 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10187 | 143 | 140 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2242 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12700 | 426 | 416 | 5 | 99.27c | $-20.70 | $-0.50 | needs ~902 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15488 | 3180 | 3142 | 31 | 98.89c | $+5.61 | $+0.02 | needs ~752 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10009 | 1122 | 1097 | 3 | 99.71c | $-10.04 | $-0.09 | needs ~2554 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15217 | 635 | 623 | 4 | 99.16c | $+4.82 | $+0.08 | needs ~479 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6061 | 6027 | 5987 | 448 | 92.63c | $-327.32 | $-0.59 | needs ~833 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12700 | 852 | 797 | 4 | 99.69c | $-171.81 | $-0.21 | needs ~1988 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10187 | 143 | 135 | 0 | 99.81c | $+23.94 | $+0.18 | needs ~1168 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12700 | 426 | 381 | 5 | 99.27c | $-218.98 | $-0.56 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15488 | 3180 | 3052 | 31 | 98.92c | $+44.50 | $+0.01 | needs ~702 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10009 | 1122 | 1061 | 3 | 99.72c | $-20.79 | $-0.02 | needs ~1459 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15217 | 635 | 605 | 4 | 99.18c | $+80.54 | $+0.13 | needs ~388 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6061 | 6027 | 5930 | 448 | 92.76c | $-3896.65 | $-0.70 | needs ~902 more bets with no loss |

