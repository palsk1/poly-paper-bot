# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17915 coin-windows from 2026-11-10T10:30 to 2026-12-20T04:45 UTC (2257 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **254 of 17915** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12406 | 825 | 800 | 4 | 99.68c | $-23.23 | $-0.29 | needs ~2997 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9972 | 142 | 139 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2243 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12406 | 415 | 405 | 5 | 99.26c | $-21.23 | $-0.52 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15108 | 3112 | 3073 | 31 | 98.89c | $-2.33 | $-0.01 | needs ~834 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9794 | 1099 | 1074 | 3 | 99.72c | $-10.85 | $-0.10 | needs ~2652 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14859 | 625 | 613 | 4 | 99.15c | $+4.70 | $+0.08 | needs ~474 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5910 | 5878 | 5840 | 426 | 92.66c | $-226.15 | $-0.42 | needs ~682 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12406 | 825 | 773 | 4 | 99.69c | $-175.78 | $-0.22 | needs ~1975 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9972 | 142 | 134 | 0 | 99.81c | $+23.76 | $+0.18 | needs ~1169 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12406 | 415 | 370 | 5 | 99.26c | $-224.40 | $-0.59 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15108 | 3112 | 2985 | 31 | 98.92c | $-34.48 | $-0.01 | needs ~782 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9794 | 1099 | 1039 | 3 | 99.72c | $-30.28 | $-0.03 | needs ~1518 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14859 | 625 | 595 | 4 | 99.17c | $+78.55 | $+0.13 | needs ~386 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5910 | 5878 | 5786 | 426 | 92.79c | $-2876.97 | $-0.53 | needs ~751 more bets with no loss |

