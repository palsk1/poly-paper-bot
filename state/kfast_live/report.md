# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17627 coin-windows from 2026-11-10T10:30 to 2026-12-19T16:00 UTC (2225 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **253 of 17627** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12213 | 807 | 783 | 4 | 99.68c | $-23.54 | $-0.30 | needs ~3003 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9821 | 142 | 139 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2243 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12213 | 410 | 400 | 5 | 99.26c | $-21.54 | $-0.54 | needs ~906 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14873 | 3068 | 3032 | 31 | 98.88c | $-4.14 | $-0.01 | needs ~847 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9652 | 1080 | 1055 | 3 | 99.71c | $-11.07 | $-0.10 | needs ~2647 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14623 | 612 | 600 | 4 | 99.14c | $+4.61 | $+0.08 | needs ~466 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5810 | 5778 | 5741 | 425 | 92.60c | $-252.45 | $-0.47 | needs ~715 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12213 | 807 | 756 | 4 | 99.69c | $-180.04 | $-0.23 | needs ~1985 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9821 | 142 | 134 | 0 | 99.81c | $+23.76 | $+0.18 | needs ~1169 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12213 | 410 | 365 | 5 | 99.26c | $-227.56 | $-0.60 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14873 | 3068 | 2945 | 31 | 98.91c | $-54.23 | $-0.02 | needs ~799 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9652 | 1080 | 1018 | 3 | 99.72c | $-34.06 | $-0.03 | needs ~1525 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14623 | 612 | 583 | 4 | 99.15c | $+76.59 | $+0.13 | needs ~382 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5810 | 5778 | 5686 | 425 | 92.73c | $-3138.99 | $-0.59 | needs ~782 more bets with no loss |

