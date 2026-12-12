# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14900 coin-windows from 2026-11-10T10:30 to 2026-12-12T20:45 UTC (1922 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **210 of 14900** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10422 | 719 | 697 | 3 | 99.67c | $-14.58 | $-0.21 | needs ~2309 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8418 | 125 | 122 | 0 | 99.81c | $+1.09 | $+0.09 | needs ~2457 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10422 | 367 | 357 | 4 | 99.25c | $-14.02 | $-0.39 | needs ~743 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12629 | 2685 | 2655 | 26 | 98.90c | $+4.74 | $+0.02 | needs ~714 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8273 | 952 | 929 | 3 | 99.72c | $-13.91 | $-0.15 | needs ~2911 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12425 | 532 | 522 | 3 | 99.13c | $+9.18 | $+0.18 | needs ~360 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4908 | 4882 | 4850 | 351 | 92.74c | $-197.78 | $-0.44 | needs ~619 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10422 | 719 | 679 | 3 | 99.68c | $-96.48 | $-0.14 | needs ~1539 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8418 | 125 | 119 | 0 | 99.81c | $+20.16 | $+0.17 | needs ~1246 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10422 | 367 | 326 | 4 | 99.24c | $-151.25 | $-0.45 | needs ~722 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12629 | 2685 | 2584 | 26 | 98.93c | $+34.35 | $+0.01 | needs ~676 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8273 | 952 | 904 | 3 | 99.73c | $-70.39 | $-0.08 | needs ~1715 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12425 | 532 | 506 | 3 | 99.15c | $+119.72 | $+0.23 | needs ~288 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4908 | 4882 | 4813 | 351 | 92.88c | $-2506.46 | $-0.56 | needs ~686 more bets with no loss |

