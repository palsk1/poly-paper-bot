# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17852 coin-windows from 2026-11-10T10:30 to 2026-12-20T03:00 UTC (2250 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **253 of 17852** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12365 | 822 | 797 | 4 | 99.68c | $-23.31 | $-0.29 | needs ~3004 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9942 | 142 | 139 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2243 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12365 | 414 | 404 | 5 | 99.26c | $-21.30 | $-0.53 | needs ~904 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15058 | 3101 | 3062 | 31 | 98.89c | $-2.93 | $-0.01 | needs ~838 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9763 | 1093 | 1068 | 3 | 99.71c | $-10.85 | $-0.10 | needs ~2637 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14808 | 622 | 610 | 4 | 99.15c | $+4.69 | $+0.08 | needs ~472 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5886 | 5854 | 5816 | 426 | 92.64c | $-234.98 | $-0.43 | needs ~694 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12365 | 822 | 770 | 4 | 99.69c | $-176.67 | $-0.23 | needs ~1978 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9942 | 142 | 134 | 0 | 99.81c | $+23.76 | $+0.18 | needs ~1169 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12365 | 414 | 369 | 5 | 99.26c | $-225.03 | $-0.59 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15058 | 3101 | 2974 | 31 | 98.92c | $-40.73 | $-0.01 | needs ~787 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9763 | 1093 | 1033 | 3 | 99.72c | $-30.82 | $-0.03 | needs ~1514 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14808 | 622 | 592 | 4 | 99.16c | $+78.19 | $+0.13 | needs ~385 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5886 | 5854 | 5762 | 426 | 92.78c | $-2965.50 | $-0.55 | needs ~762 more bets with no loss |

