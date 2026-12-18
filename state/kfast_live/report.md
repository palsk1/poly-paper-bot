# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16988 coin-windows from 2026-11-10T10:30 to 2026-12-18T11:15 UTC (2154 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **243 of 16988** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11793 | 782 | 758 | 4 | 99.68c | $-23.77 | $-0.31 | needs ~2959 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9498 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11793 | 393 | 383 | 5 | 99.25c | $-22.41 | $-0.58 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14344 | 2974 | 2940 | 30 | 98.87c | $-0.92 | $-0.00 | needs ~799 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9334 | 1043 | 1019 | 3 | 99.71c | $-11.71 | $-0.11 | needs ~2685 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14103 | 593 | 582 | 4 | 99.12c | $+4.23 | $+0.07 | needs ~462 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5607 | 5577 | 5540 | 403 | 92.65c | $-200.91 | $-0.39 | needs ~636 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11793 | 782 | 735 | 4 | 99.69c | $-184.01 | $-0.25 | needs ~1978 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9498 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11793 | 393 | 348 | 5 | 99.25c | $-236.28 | $-0.66 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14344 | 2974 | 2856 | 30 | 98.90c | $-22.66 | $-0.01 | needs ~753 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9334 | 1043 | 986 | 3 | 99.72c | $-42.64 | $-0.04 | needs ~1559 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14103 | 593 | 565 | 4 | 99.14c | $+71.60 | $+0.13 | needs ~381 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5607 | 5577 | 5492 | 403 | 92.79c | $-2608.92 | $-0.51 | needs ~706 more bets with no loss |

