# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15503 coin-windows from 2026-11-10T10:30 to 2026-12-14T14:00 UTC (1989 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **218 of 15503** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10834 | 745 | 721 | 3 | 99.67c | $-14.18 | $-0.20 | needs ~2307 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8755 | 131 | 128 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2083 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10834 | 378 | 368 | 4 | 99.25c | $-13.30 | $-0.36 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13131 | 2773 | 2741 | 26 | 98.89c | $+13.75 | $+0.05 | needs ~621 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8608 | 989 | 966 | 3 | 99.71c | $-12.54 | $-0.13 | needs ~2713 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12915 | 558 | 548 | 3 | 99.14c | $+10.40 | $+0.19 | needs ~350 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5112 | 5086 | 5052 | 366 | 92.73c | $-205.01 | $-0.44 | needs ~634 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10834 | 745 | 701 | 3 | 99.68c | $-90.84 | $-0.13 | needs ~1525 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8755 | 131 | 125 | 0 | 99.80c | $+22.85 | $+0.18 | needs ~1139 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10834 | 378 | 336 | 4 | 99.25c | $-144.34 | $-0.42 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13131 | 2773 | 2665 | 26 | 98.93c | $+123.98 | $+0.05 | needs ~582 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8608 | 989 | 941 | 3 | 99.72c | $-54.60 | $-0.06 | needs ~1607 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12915 | 558 | 532 | 3 | 99.16c | $+133.34 | $+0.25 | needs ~276 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5112 | 5086 | 5011 | 366 | 92.87c | $-2592.32 | $-0.55 | needs ~701 more bets with no loss |

