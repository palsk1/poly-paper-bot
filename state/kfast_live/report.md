# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20894 coin-windows from 2026-11-10T10:30 to 2026-12-25T15:00 UTC (2588 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **293 of 20894** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14386 | 958 | 931 | 4 | 99.70c | $-21.70 | $-0.23 | needs ~3117 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11498 | 158 | 155 | 0 | 99.81c | $+1.40 | $+0.09 | needs ~2388 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14386 | 469 | 458 | 5 | 99.28c | $-18.23 | $-0.40 | needs ~879 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17596 | 3554 | 3511 | 35 | 98.90c | $-2.14 | $-0.01 | needs ~883 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11316 | 1266 | 1239 | 3 | 99.72c | $-8.43 | $-0.07 | needs ~2576 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17280 | 723 | 710 | 5 | 99.24c | $-4.24 | $-0.06 | needs ~720 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6888 | 6851 | 6810 | 505 | 92.67c | $-356.81 | $-0.56 | needs ~904 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14386 | 958 | 902 | 4 | 99.70c | $-150.70 | $-0.16 | needs ~1978 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11498 | 158 | 150 | 0 | 99.81c | $+25.64 | $+0.17 | needs ~1201 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14386 | 469 | 419 | 5 | 99.28c | $-195.38 | $-0.45 | needs ~859 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17596 | 3554 | 3411 | 35 | 98.93c | $-24.21 | $-0.01 | needs ~814 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11316 | 1266 | 1203 | 3 | 99.73c | $+6.36 | $+0.01 | needs ~1396 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17280 | 723 | 692 | 5 | 99.25c | $-3.06 | $-0.00 | needs ~587 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6888 | 6851 | 6752 | 505 | 92.80c | $-4201.30 | $-0.66 | needs ~975 more bets with no loss |

