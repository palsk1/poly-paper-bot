# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21767 coin-windows from 2026-11-10T10:30 to 2026-12-26T21:15 UTC (2685 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **317 of 21767** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14936 | 1026 | 998 | 4 | 99.70c | $-20.48 | $-0.21 | needs ~3068 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11924 | 182 | 179 | 0 | 99.81c | $+1.50 | $+0.08 | needs ~2563 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14936 | 489 | 478 | 5 | 99.28c | $-16.63 | $-0.35 | needs ~850 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18294 | 3695 | 3652 | 36 | 98.90c | $+0.29 | $+0.00 | needs ~873 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11736 | 1377 | 1350 | 4 | 99.69c | $-13.13 | $-0.10 | needs ~2643 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17966 | 774 | 761 | 5 | 99.26c | $-2.51 | $-0.03 | needs ~716 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7229 | 7191 | 7149 | 520 | 92.73c | $-315.28 | $-0.47 | needs ~856 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14936 | 1026 | 968 | 4 | 99.70c | $-133.32 | $-0.14 | needs ~1919 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11924 | 182 | 173 | 0 | 99.82c | $+28.64 | $+0.16 | needs ~1225 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14936 | 489 | 437 | 5 | 99.28c | $-179.81 | $-0.40 | needs ~829 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18294 | 3695 | 3547 | 36 | 98.93c | $+3.88 | $+0.00 | needs ~797 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11736 | 1377 | 1313 | 4 | 99.70c | $-31.84 | $-0.02 | needs ~1514 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17966 | 774 | 743 | 5 | 99.27c | $+17.93 | $+0.02 | needs ~575 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7229 | 7191 | 7090 | 520 | 92.86c | $-3794.92 | $-0.57 | needs ~928 more bets with no loss |

