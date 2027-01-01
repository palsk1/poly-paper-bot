# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25355 coin-windows from 2026-11-10T10:30 to 2027-01-01T13:15 UTC (3084 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **370 of 25355** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17324 | 1177 | 1149 | 4 | 99.68c | $-16.01 | $-0.14 | needs ~2658 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13755 | 207 | 204 | 0 | 99.79c | $+2.09 | $+0.10 | needs ~2038 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17324 | 570 | 559 | 5 | 99.26c | $-9.96 | $-0.18 | needs ~733 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21263 | 4166 | 4123 | 40 | 98.90c | $+8.04 | $+0.02 | needs ~833 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13530 | 1579 | 1551 | 4 | 99.71c | $-10.99 | $-0.07 | needs ~2699 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20888 | 898 | 884 | 6 | 99.30c | $-8.42 | $-0.10 | needs ~911 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8353 | 8307 | 8263 | 606 | 92.77c | $-440.05 | $-0.57 | needs ~1075 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17324 | 1177 | 1116 | 4 | 99.69c | $-78.21 | $-0.07 | needs ~1634 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13755 | 207 | 196 | 0 | 99.80c | $+36.54 | $+0.18 | needs ~1047 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17324 | 570 | 512 | 5 | 99.25c | $-114.05 | $-0.22 | needs ~711 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21263 | 4166 | 4000 | 40 | 98.93c | $+90.50 | $+0.02 | needs ~734 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13530 | 1579 | 1512 | 4 | 99.71c | $+5.40 | $+0.00 | needs ~1441 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20888 | 898 | 865 | 6 | 99.31c | $-32.04 | $-0.04 | needs ~726 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8353 | 8307 | 8192 | 606 | 92.88c | $-5097.15 | $-0.66 | needs ~1151 more bets with no loss |

