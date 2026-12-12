# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14612 coin-windows from 2026-11-10T10:30 to 2026-12-12T03:30 UTC (1890 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **203 of 14612** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10246 | 692 | 671 | 2 | 99.67c | $-5.00 | $-0.07 | needs ~1694 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8283 | 115 | 112 | 0 | 99.80c | $+1.08 | $+0.10 | needs ~2277 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10246 | 353 | 343 | 3 | 99.24c | $-4.89 | $-0.14 | needs ~570 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12410 | 2614 | 2585 | 24 | 98.90c | $+16.42 | $+0.06 | needs ~575 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8144 | 926 | 904 | 3 | 99.72c | $-14.28 | $-0.16 | needs ~2920 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12213 | 514 | 504 | 3 | 99.12c | $+8.45 | $+0.17 | needs ~363 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4775 | 4749 | 4718 | 338 | 92.76c | $-168.97 | $-0.38 | needs ~574 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10246 | 692 | 653 | 2 | 99.68c | $-2.45 | $-0.00 | needs ~1091 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8283 | 115 | 109 | 0 | 99.81c | $+19.19 | $+0.17 | needs ~1205 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10246 | 353 | 313 | 3 | 99.24c | $-59.70 | $-0.18 | needs ~551 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12410 | 2614 | 2518 | 24 | 98.93c | $+150.86 | $+0.06 | needs ~541 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8144 | 926 | 880 | 3 | 99.73c | $-75.67 | $-0.09 | needs ~1729 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12213 | 514 | 489 | 3 | 99.13c | $+111.26 | $+0.23 | needs ~294 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4775 | 4749 | 4681 | 338 | 92.90c | $-2204.42 | $-0.50 | needs ~638 more bets with no loss |

