# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17807 coin-windows from 2026-11-10T10:30 to 2026-12-20T06:00 UTC (2245 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **252 of 17807** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12335 | 821 | 796 | 4 | 99.68c | $-23.31 | $-0.29 | needs ~3000 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9920 | 142 | 139 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2226 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12335 | 415 | 405 | 5 | 99.27c | $-21.25 | $-0.52 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15023 | 3092 | 3054 | 31 | 98.89c | $-2.83 | $-0.01 | needs ~836 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9742 | 1091 | 1066 | 3 | 99.71c | $-10.97 | $-0.10 | needs ~2655 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14771 | 619 | 607 | 4 | 99.15c | $+4.66 | $+0.08 | needs ~471 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5869 | 5837 | 5799 | 426 | 92.63c | $-237.62 | $-0.44 | needs ~696 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12335 | 821 | 769 | 4 | 99.69c | $-176.76 | $-0.23 | needs ~1977 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9920 | 142 | 134 | 0 | 99.81c | $+23.85 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12335 | 415 | 370 | 5 | 99.26c | $-224.53 | $-0.59 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15023 | 3092 | 2967 | 31 | 98.92c | $-40.60 | $-0.01 | needs ~786 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9742 | 1091 | 1031 | 3 | 99.72c | $-32.05 | $-0.03 | needs ~1523 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14771 | 619 | 589 | 4 | 99.16c | $+77.64 | $+0.13 | needs ~384 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5869 | 5837 | 5745 | 426 | 92.76c | $-2991.79 | $-0.56 | needs ~764 more bets with no loss |

