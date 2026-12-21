# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18077 coin-windows from 2026-11-10T10:30 to 2026-12-21T04:00 UTC (2275 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **256 of 18077** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12515 | 843 | 818 | 4 | 99.69c | $-23.06 | $-0.28 | needs ~3025 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10052 | 142 | 139 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2226 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12515 | 424 | 414 | 5 | 99.27c | $-20.80 | $-0.50 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15259 | 3148 | 3110 | 31 | 98.89c | $+1.52 | $+0.00 | needs ~796 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9878 | 1108 | 1083 | 3 | 99.71c | $-10.50 | $-0.10 | needs ~2606 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14999 | 631 | 619 | 4 | 99.16c | $+4.75 | $+0.08 | needs ~478 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5964 | 5932 | 5893 | 437 | 92.64c | $-291.63 | $-0.53 | needs ~780 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12515 | 843 | 791 | 4 | 99.69c | $-172.56 | $-0.22 | needs ~1980 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10052 | 142 | 134 | 0 | 99.81c | $+23.85 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12515 | 424 | 379 | 5 | 99.27c | $-219.98 | $-0.56 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15259 | 3148 | 3022 | 31 | 98.92c | $+3.99 | $+0.00 | needs ~745 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9878 | 1108 | 1047 | 3 | 99.72c | $-26.51 | $-0.02 | needs ~1493 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14999 | 631 | 601 | 4 | 99.17c | $+79.54 | $+0.13 | needs ~388 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5964 | 5932 | 5839 | 437 | 92.78c | $-3534.07 | $-0.65 | needs ~849 more bets with no loss |

