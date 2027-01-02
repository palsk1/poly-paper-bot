# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25922 coin-windows from 2026-11-10T10:30 to 2027-01-02T09:45 UTC (3147 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **380 of 25922** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 217 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17715 | 1191 | 1162 | 4 | 99.68c | $-15.45 | $-0.13 | needs ~2599 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14075 | 211 | 208 | 0 | 99.80c | $+2.10 | $+0.10 | needs ~2067 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17715 | 583 | 572 | 5 | 99.25c | $-8.87 | $-0.15 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21744 | 4224 | 4180 | 40 | 98.90c | $+13.00 | $+0.03 | needs ~784 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13839 | 1605 | 1577 | 4 | 99.71c | $-10.85 | $-0.07 | needs ~2723 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21369 | 912 | 898 | 6 | 99.31c | $-8.27 | $-0.09 | needs ~920 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8505 | 8459 | 8414 | 615 | 92.75c | $-414.19 | $-0.53 | needs ~1037 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17715 | 1191 | 1129 | 4 | 99.69c | $-71.46 | $-0.06 | needs ~1594 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14075 | 211 | 200 | 0 | 99.80c | $+36.99 | $+0.18 | needs ~1052 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17715 | 583 | 525 | 5 | 99.25c | $-102.97 | $-0.19 | needs ~693 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21744 | 4224 | 4056 | 40 | 98.93c | $+141.49 | $+0.03 | needs ~683 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13839 | 1605 | 1537 | 4 | 99.71c | $+8.99 | $+0.01 | needs ~1439 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21369 | 912 | 879 | 6 | 99.32c | $-29.48 | $-0.03 | needs ~730 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8505 | 8459 | 8343 | 615 | 92.87c | $-4847.88 | $-0.62 | needs ~1113 more bets with no loss |

