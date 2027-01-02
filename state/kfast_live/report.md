# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 26147 coin-windows from 2026-11-10T10:30 to 2027-01-02T16:15 UTC (3172 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **383 of 26147** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 217 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17860 | 1196 | 1167 | 4 | 99.68c | $-15.40 | $-0.13 | needs ~2603 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14193 | 212 | 209 | 0 | 99.80c | $+2.10 | $+0.10 | needs ~2077 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17860 | 585 | 574 | 5 | 99.25c | $-8.77 | $-0.15 | needs ~714 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21929 | 4253 | 4209 | 40 | 98.91c | $+14.17 | $+0.03 | needs ~775 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13949 | 1612 | 1584 | 4 | 99.71c | $-10.78 | $-0.07 | needs ~2725 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21553 | 915 | 901 | 6 | 99.31c | $-8.26 | $-0.09 | needs ~923 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8570 | 8524 | 8479 | 618 | 92.76c | $-403.79 | $-0.51 | needs ~1024 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17860 | 1196 | 1134 | 4 | 99.69c | $-70.61 | $-0.06 | needs ~1594 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14193 | 212 | 201 | 0 | 99.80c | $+37.08 | $+0.18 | needs ~1054 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17860 | 585 | 527 | 5 | 99.25c | $-101.97 | $-0.19 | needs ~692 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21929 | 4253 | 4084 | 40 | 98.93c | $+153.74 | $+0.04 | needs ~674 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13949 | 1612 | 1544 | 4 | 99.71c | $+10.26 | $+0.01 | needs ~1436 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21553 | 915 | 882 | 6 | 99.32c | $-29.12 | $-0.03 | needs ~732 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8570 | 8524 | 8408 | 618 | 92.87c | $-4745.63 | $-0.60 | needs ~1100 more bets with no loss |

