# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25400 coin-windows from 2026-11-10T10:30 to 2027-01-01T14:30 UTC (3089 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **372 of 25400** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17354 | 1178 | 1150 | 4 | 99.68c | $-16.01 | $-0.14 | needs ~2660 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13780 | 208 | 205 | 0 | 99.79c | $+2.09 | $+0.10 | needs ~2048 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17354 | 571 | 560 | 5 | 99.26c | $-9.91 | $-0.18 | needs ~733 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21302 | 4169 | 4126 | 40 | 98.90c | $+8.14 | $+0.02 | needs ~832 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13552 | 1579 | 1551 | 4 | 99.71c | $-10.99 | $-0.07 | needs ~2699 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20927 | 900 | 886 | 6 | 99.30c | $-8.42 | $-0.10 | needs ~913 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8364 | 8318 | 8274 | 606 | 92.77c | $-434.34 | $-0.56 | needs ~1067 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17354 | 1178 | 1117 | 4 | 99.69c | $-78.12 | $-0.07 | needs ~1635 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13780 | 208 | 197 | 0 | 99.80c | $+36.63 | $+0.18 | needs ~1049 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17354 | 571 | 513 | 5 | 99.25c | $-113.55 | $-0.21 | needs ~711 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21302 | 4169 | 4003 | 40 | 98.93c | $+91.62 | $+0.02 | needs ~734 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13552 | 1579 | 1512 | 4 | 99.71c | $+5.40 | $+0.00 | needs ~1441 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20927 | 900 | 867 | 6 | 99.32c | $-31.86 | $-0.04 | needs ~727 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8364 | 8318 | 8203 | 606 | 92.89c | $-5041.54 | $-0.66 | needs ~1143 more bets with no loss |

