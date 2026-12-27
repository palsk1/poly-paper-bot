# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22154 coin-windows from 2026-11-10T10:30 to 2026-12-27T11:45 UTC (2728 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **323 of 22154** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15181 | 1057 | 1029 | 4 | 99.68c | $-18.52 | $-0.18 | needs ~2778 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12105 | 188 | 185 | 0 | 99.82c | $+1.53 | $+0.08 | needs ~2593 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15181 | 506 | 495 | 5 | 99.25c | $-14.19 | $-0.29 | needs ~786 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18610 | 3775 | 3732 | 36 | 98.90c | $+7.98 | $+0.02 | needs ~795 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11920 | 1425 | 1397 | 4 | 99.69c | $-12.31 | $-0.09 | needs ~2611 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18273 | 801 | 788 | 5 | 99.27c | $-1.79 | $-0.02 | needs ~719 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7381 | 7342 | 7300 | 529 | 92.75c | $-313.26 | $-0.46 | needs ~859 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15181 | 1057 | 999 | 4 | 99.69c | $-111.59 | $-0.11 | needs ~1752 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12105 | 188 | 179 | 0 | 99.82c | $+29.45 | $+0.16 | needs ~1227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15181 | 506 | 453 | 5 | 99.25c | $-155.77 | $-0.33 | needs ~765 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18610 | 3775 | 3626 | 36 | 98.93c | $+81.75 | $+0.02 | needs ~718 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11920 | 1425 | 1360 | 4 | 99.70c | $-19.97 | $-0.01 | needs ~1474 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18273 | 801 | 770 | 5 | 99.29c | $+27.21 | $+0.04 | needs ~571 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7381 | 7342 | 7238 | 529 | 92.87c | $-3785.81 | $-0.56 | needs ~931 more bets with no loss |

