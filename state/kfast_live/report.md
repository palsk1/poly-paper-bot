# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20849 coin-windows from 2026-11-10T10:30 to 2026-12-25T13:45 UTC (2583 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **293 of 20849** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14343 | 957 | 930 | 4 | 99.70c | $-21.70 | $-0.23 | needs ~3113 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11462 | 158 | 155 | 0 | 99.81c | $+1.40 | $+0.09 | needs ~2388 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14343 | 469 | 458 | 5 | 99.28c | $-18.23 | $-0.40 | needs ~879 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17552 | 3553 | 3510 | 35 | 98.90c | $-2.17 | $-0.01 | needs ~883 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11279 | 1263 | 1236 | 3 | 99.72c | $-8.43 | $-0.07 | needs ~2569 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17237 | 723 | 710 | 5 | 99.24c | $-4.24 | $-0.06 | needs ~720 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6885 | 6848 | 6807 | 505 | 92.67c | $-359.20 | $-0.57 | needs ~907 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14343 | 957 | 901 | 4 | 99.70c | $-150.79 | $-0.17 | needs ~1977 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11462 | 158 | 150 | 0 | 99.81c | $+25.64 | $+0.17 | needs ~1201 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14343 | 469 | 419 | 5 | 99.28c | $-195.38 | $-0.45 | needs ~859 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17552 | 3553 | 3410 | 35 | 98.93c | $-24.47 | $-0.01 | needs ~814 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11279 | 1263 | 1200 | 3 | 99.73c | $+6.09 | $+0.01 | needs ~1395 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17237 | 723 | 692 | 5 | 99.25c | $-3.06 | $-0.00 | needs ~587 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6885 | 6848 | 6749 | 505 | 92.80c | $-4223.88 | $-0.67 | needs ~978 more bets with no loss |

