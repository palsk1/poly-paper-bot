# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17889 coin-windows from 2026-11-10T10:30 to 2026-12-20T08:30 UTC (2255 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **256 of 17889** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12384 | 823 | 798 | 4 | 99.68c | $-23.14 | $-0.29 | needs ~2969 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9961 | 142 | 139 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2226 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12384 | 418 | 408 | 5 | 99.26c | $-21.03 | $-0.51 | needs ~900 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15087 | 3107 | 3069 | 31 | 98.89c | $-2.35 | $-0.01 | needs ~834 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9782 | 1096 | 1071 | 3 | 99.71c | $-10.89 | $-0.10 | needs ~2652 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14833 | 623 | 611 | 4 | 99.15c | $+4.67 | $+0.08 | needs ~474 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5899 | 5867 | 5829 | 429 | 92.61c | $-239.91 | $-0.44 | needs ~699 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12384 | 823 | 771 | 4 | 99.69c | $-175.20 | $-0.22 | needs ~1962 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9961 | 142 | 134 | 0 | 99.81c | $+23.85 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12384 | 418 | 373 | 5 | 99.26c | $-222.46 | $-0.58 | needs ~878 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15087 | 3107 | 2982 | 31 | 98.92c | $-35.41 | $-0.01 | needs ~784 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9782 | 1096 | 1036 | 3 | 99.72c | $-30.90 | $-0.03 | needs ~1520 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14833 | 623 | 593 | 4 | 99.17c | $+78.09 | $+0.13 | needs ~385 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5899 | 5867 | 5775 | 429 | 92.75c | $-3016.93 | $-0.56 | needs ~768 more bets with no loss |

