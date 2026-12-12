# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14774 coin-windows from 2026-11-10T10:30 to 2026-12-12T08:00 UTC (1908 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **206 of 14774** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10349 | 709 | 687 | 2 | 99.67c | $-4.82 | $-0.07 | needs ~1705 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8360 | 123 | 120 | 0 | 99.81c | $+1.09 | $+0.09 | needs ~2417 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10349 | 362 | 352 | 3 | 99.25c | $-4.38 | $-0.12 | needs ~566 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12545 | 2664 | 2635 | 25 | 98.91c | $+9.63 | $+0.04 | needs ~661 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8213 | 937 | 914 | 3 | 99.72c | $-14.07 | $-0.15 | needs ~2901 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12342 | 524 | 514 | 3 | 99.13c | $+8.52 | $+0.17 | needs ~369 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4847 | 4821 | 4789 | 345 | 92.77c | $-197.21 | $-0.44 | needs ~619 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10349 | 709 | 669 | 2 | 99.68c | $+0.49 | $+0.00 | needs ~1090 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8360 | 123 | 117 | 0 | 99.81c | $+19.98 | $+0.17 | needs ~1237 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10349 | 362 | 321 | 3 | 99.24c | $-54.88 | $-0.17 | needs ~548 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12545 | 2664 | 2564 | 25 | 98.94c | $+83.45 | $+0.03 | needs ~624 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8213 | 937 | 890 | 3 | 99.72c | $-73.03 | $-0.08 | needs ~1717 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12342 | 524 | 499 | 3 | 99.15c | $+112.72 | $+0.22 | needs ~298 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4847 | 4821 | 4752 | 345 | 92.92c | $-2492.30 | $-0.56 | needs ~685 more bets with no loss |

