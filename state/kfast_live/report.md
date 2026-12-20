# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18032 coin-windows from 2026-11-10T10:30 to 2026-12-20T23:45 UTC (2270 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **254 of 18032** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12481 | 840 | 815 | 4 | 99.69c | $-23.09 | $-0.28 | needs ~3021 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10028 | 142 | 139 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2226 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12481 | 424 | 414 | 5 | 99.27c | $-20.80 | $-0.50 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15220 | 3143 | 3105 | 31 | 98.89c | $+1.33 | $+0.00 | needs ~797 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9853 | 1106 | 1081 | 3 | 99.71c | $-10.51 | $-0.10 | needs ~2603 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14960 | 630 | 618 | 4 | 99.16c | $+4.70 | $+0.08 | needs ~478 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5952 | 5920 | 5881 | 436 | 92.65c | $-293.54 | $-0.54 | needs ~783 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12481 | 840 | 788 | 4 | 99.69c | $-173.10 | $-0.22 | needs ~1979 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10028 | 142 | 134 | 0 | 99.81c | $+23.85 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12481 | 424 | 379 | 5 | 99.27c | $-219.98 | $-0.56 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15220 | 3143 | 3017 | 31 | 98.92c | $+2.11 | $+0.00 | needs ~746 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9853 | 1106 | 1045 | 3 | 99.72c | $-26.78 | $-0.03 | needs ~1492 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14960 | 630 | 600 | 4 | 99.17c | $+78.99 | $+0.13 | needs ~388 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5952 | 5920 | 5827 | 436 | 92.78c | $-3553.06 | $-0.65 | needs ~852 more bets with no loss |

