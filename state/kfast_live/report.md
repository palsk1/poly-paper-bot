# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17852 coin-windows from 2026-11-10T10:30 to 2026-12-20T11:30 UTC (2250 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **252 of 17852** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12365 | 824 | 799 | 4 | 99.68c | $-23.27 | $-0.29 | needs ~3002 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9940 | 142 | 139 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2226 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12365 | 415 | 405 | 5 | 99.27c | $-21.25 | $-0.52 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15062 | 3101 | 3063 | 31 | 98.89c | $-2.50 | $-0.01 | needs ~834 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9764 | 1095 | 1070 | 3 | 99.71c | $-10.86 | $-0.10 | needs ~2644 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14808 | 622 | 610 | 4 | 99.15c | $+4.67 | $+0.08 | needs ~473 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5883 | 5851 | 5813 | 428 | 92.63c | $-248.42 | $-0.46 | needs ~712 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12365 | 824 | 772 | 4 | 99.69c | $-176.12 | $-0.23 | needs ~1976 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9940 | 142 | 134 | 0 | 99.81c | $+23.85 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12365 | 415 | 370 | 5 | 99.26c | $-224.53 | $-0.59 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15062 | 3101 | 2976 | 31 | 98.92c | $-36.94 | $-0.01 | needs ~784 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9764 | 1095 | 1035 | 3 | 99.72c | $-30.81 | $-0.03 | needs ~1517 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14808 | 622 | 592 | 4 | 99.17c | $+78.00 | $+0.13 | needs ~385 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5883 | 5851 | 5759 | 428 | 92.76c | $-3099.37 | $-0.57 | needs ~781 more bets with no loss |

