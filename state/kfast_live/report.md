# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14972 coin-windows from 2026-11-10T10:30 to 2026-12-12T22:45 UTC (1930 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **212 of 14972** windows. Reading the Kalshi book takes about 146 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10470 | 725 | 703 | 3 | 99.67c | $-14.50 | $-0.21 | needs ~2312 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8456 | 127 | 124 | 0 | 99.81c | $+1.09 | $+0.09 | needs ~2497 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10470 | 370 | 360 | 4 | 99.25c | $-13.84 | $-0.38 | needs ~742 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12687 | 2698 | 2668 | 26 | 98.89c | $+6.26 | $+0.02 | needs ~698 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8311 | 959 | 936 | 3 | 99.72c | $-13.76 | $-0.15 | needs ~2898 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12482 | 537 | 527 | 3 | 99.13c | $+9.85 | $+0.19 | needs ~348 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4938 | 4912 | 4880 | 352 | 92.74c | $-188.46 | $-0.41 | needs ~606 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10470 | 725 | 684 | 3 | 99.68c | $-95.31 | $-0.14 | needs ~1538 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8456 | 127 | 121 | 0 | 99.82c | $+20.34 | $+0.17 | needs ~1254 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10470 | 370 | 329 | 4 | 99.25c | $-149.50 | $-0.44 | needs ~721 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12687 | 2698 | 2597 | 26 | 98.93c | $+49.87 | $+0.02 | needs ~660 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8311 | 959 | 911 | 3 | 99.73c | $-68.46 | $-0.07 | needs ~1706 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12482 | 537 | 511 | 3 | 99.14c | $+126.30 | $+0.24 | needs ~278 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4938 | 4912 | 4842 | 352 | 92.88c | $-2413.55 | $-0.53 | needs ~673 more bets with no loss |

