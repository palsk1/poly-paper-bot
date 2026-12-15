# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15701 coin-windows from 2026-11-10T10:30 to 2026-12-15T11:30 UTC (2011 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **222 of 15701** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10959 | 747 | 723 | 3 | 99.67c | $-14.16 | $-0.20 | needs ~2309 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8854 | 131 | 128 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2083 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10959 | 380 | 370 | 4 | 99.25c | $-13.20 | $-0.36 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13296 | 2802 | 2770 | 26 | 98.88c | $+20.51 | $+0.07 | needs ~545 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8709 | 998 | 975 | 3 | 99.71c | $-12.50 | $-0.13 | needs ~2730 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13079 | 568 | 558 | 3 | 99.14c | $+11.54 | $+0.21 | needs ~331 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5180 | 5153 | 5118 | 371 | 92.72c | $-209.25 | $-0.44 | needs ~642 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10959 | 747 | 703 | 3 | 99.68c | $-90.48 | $-0.13 | needs ~1526 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8854 | 131 | 125 | 0 | 99.80c | $+22.85 | $+0.18 | needs ~1139 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10959 | 380 | 338 | 4 | 99.25c | $-143.34 | $-0.41 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13296 | 2802 | 2692 | 26 | 98.91c | $+189.92 | $+0.07 | needs ~507 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8709 | 998 | 948 | 3 | 99.72c | $-53.60 | $-0.06 | needs ~1607 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13079 | 568 | 542 | 3 | 99.15c | $+145.41 | $+0.27 | needs ~258 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5180 | 5153 | 5075 | 371 | 92.86c | $-2642.56 | $-0.56 | needs ~708 more bets with no loss |

