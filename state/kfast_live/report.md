# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17807 coin-windows from 2026-11-10T10:30 to 2026-12-20T01:45 UTC (2245 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **252 of 17807** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12341 | 820 | 795 | 4 | 99.68c | $-23.31 | $-0.29 | needs ~2996 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9922 | 142 | 139 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2243 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12341 | 414 | 404 | 5 | 99.26c | $-21.30 | $-0.53 | needs ~904 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15023 | 3092 | 3054 | 31 | 98.89c | $-3.08 | $-0.01 | needs ~839 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9742 | 1092 | 1067 | 3 | 99.71c | $-10.86 | $-0.10 | needs ~2636 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14772 | 619 | 607 | 4 | 99.15c | $+4.66 | $+0.08 | needs ~471 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5865 | 5833 | 5795 | 426 | 92.63c | $-242.23 | $-0.45 | needs ~703 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12341 | 820 | 768 | 4 | 99.69c | $-176.85 | $-0.23 | needs ~1975 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9922 | 142 | 134 | 0 | 99.81c | $+23.76 | $+0.18 | needs ~1169 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12341 | 414 | 369 | 5 | 99.26c | $-225.03 | $-0.59 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15023 | 3092 | 2967 | 31 | 98.92c | $-42.73 | $-0.01 | needs ~789 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9742 | 1092 | 1032 | 3 | 99.72c | $-31.00 | $-0.03 | needs ~1515 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14772 | 619 | 589 | 4 | 99.16c | $+77.64 | $+0.13 | needs ~384 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5865 | 5833 | 5741 | 426 | 92.76c | $-3037.86 | $-0.57 | needs ~771 more bets with no loss |

