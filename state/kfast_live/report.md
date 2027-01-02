# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25652 coin-windows from 2026-11-10T10:30 to 2027-01-02T00:30 UTC (3117 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **375 of 25652** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17540 | 1181 | 1153 | 4 | 99.68c | $-15.88 | $-0.14 | needs ~2646 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13936 | 209 | 206 | 0 | 99.80c | $+2.09 | $+0.10 | needs ~2058 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17540 | 575 | 564 | 5 | 99.26c | $-9.63 | $-0.17 | needs ~729 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21523 | 4193 | 4150 | 40 | 98.90c | $+11.40 | $+0.03 | needs ~797 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13702 | 1591 | 1563 | 4 | 99.71c | $-10.93 | $-0.07 | needs ~2711 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21148 | 907 | 893 | 6 | 99.31c | $-8.39 | $-0.09 | needs ~919 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8417 | 8371 | 8327 | 610 | 92.77c | $-440.00 | $-0.57 | needs ~1077 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17540 | 1181 | 1120 | 4 | 99.69c | $-76.55 | $-0.07 | needs ~1625 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13936 | 209 | 198 | 0 | 99.80c | $+36.72 | $+0.18 | needs ~1051 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17540 | 575 | 517 | 5 | 99.25c | $-110.66 | $-0.21 | needs ~707 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21523 | 4193 | 4027 | 40 | 98.92c | $+124.74 | $+0.03 | needs ~699 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13702 | 1591 | 1524 | 4 | 99.71c | $+7.03 | $+0.00 | needs ~1440 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21148 | 907 | 874 | 6 | 99.32c | $-31.04 | $-0.04 | needs ~731 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8417 | 8371 | 8256 | 610 | 92.89c | $-5099.70 | $-0.66 | needs ~1153 more bets with no loss |

