# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15458 coin-windows from 2026-11-10T10:30 to 2026-12-14T12:45 UTC (1984 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **218 of 15458** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10810 | 744 | 720 | 3 | 99.67c | $-14.18 | $-0.20 | needs ~2304 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8736 | 130 | 127 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2067 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10810 | 378 | 368 | 4 | 99.25c | $-13.30 | $-0.36 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13096 | 2766 | 2734 | 26 | 98.89c | $+13.40 | $+0.05 | needs ~624 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8591 | 986 | 963 | 3 | 99.71c | $-12.56 | $-0.13 | needs ~2709 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12881 | 555 | 545 | 3 | 99.14c | $+10.39 | $+0.19 | needs ~348 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5093 | 5067 | 5033 | 365 | 92.72c | $-205.38 | $-0.44 | needs ~634 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10810 | 744 | 700 | 3 | 99.68c | $-90.93 | $-0.13 | needs ~1524 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8736 | 130 | 124 | 0 | 99.80c | $+22.76 | $+0.18 | needs ~1135 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10810 | 378 | 336 | 4 | 99.25c | $-144.34 | $-0.42 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13096 | 2766 | 2660 | 26 | 98.92c | $+120.37 | $+0.05 | needs ~586 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8591 | 986 | 938 | 3 | 99.72c | $-54.98 | $-0.06 | needs ~1605 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12881 | 555 | 529 | 3 | 99.16c | $+132.98 | $+0.25 | needs ~275 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5093 | 5067 | 4992 | 365 | 92.86c | $-2595.84 | $-0.56 | needs ~701 more bets with no loss |

