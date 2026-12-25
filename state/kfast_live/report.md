# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20804 coin-windows from 2026-11-10T10:30 to 2026-12-25T12:30 UTC (2578 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **291 of 20804** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14314 | 954 | 927 | 4 | 99.70c | $-21.71 | $-0.23 | needs ~3105 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11440 | 157 | 154 | 0 | 99.81c | $+1.40 | $+0.09 | needs ~2373 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14314 | 468 | 458 | 5 | 99.28c | $-18.24 | $-0.40 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17514 | 3546 | 3503 | 35 | 98.90c | $-2.51 | $-0.01 | needs ~886 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11259 | 1261 | 1234 | 3 | 99.72c | $-8.44 | $-0.07 | needs ~2567 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17200 | 723 | 710 | 5 | 99.24c | $-4.24 | $-0.06 | needs ~720 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6868 | 6831 | 6790 | 505 | 92.66c | $-362.22 | $-0.57 | needs ~910 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14314 | 954 | 898 | 4 | 99.70c | $-151.15 | $-0.17 | needs ~1975 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11440 | 157 | 149 | 0 | 99.81c | $+25.55 | $+0.17 | needs ~1197 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14314 | 468 | 419 | 5 | 99.28c | $-195.39 | $-0.45 | needs ~860 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17514 | 3546 | 3404 | 35 | 98.93c | $-27.98 | $-0.01 | needs ~817 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11259 | 1261 | 1198 | 3 | 99.73c | $+5.82 | $+0.00 | needs ~1394 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17200 | 723 | 692 | 5 | 99.25c | $-3.06 | $-0.00 | needs ~587 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6868 | 6831 | 6732 | 505 | 92.79c | $-4254.05 | $-0.68 | needs ~981 more bets with no loss |

