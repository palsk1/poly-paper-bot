# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21830 coin-windows from 2026-11-10T10:30 to 2026-12-27T01:00 UTC (2692 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **318 of 21830** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14985 | 1033 | 1005 | 4 | 99.69c | $-19.78 | $-0.20 | needs ~2947 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11960 | 179 | 176 | 0 | 99.81c | $+1.48 | $+0.08 | needs ~2556 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14985 | 495 | 484 | 5 | 99.26c | $-15.66 | $-0.32 | needs ~822 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18351 | 3712 | 3669 | 36 | 98.91c | $+0.46 | $+0.00 | needs ~875 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11774 | 1385 | 1357 | 4 | 99.69c | $-13.12 | $-0.10 | needs ~2654 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18017 | 777 | 764 | 5 | 99.27c | $-3.08 | $-0.04 | needs ~737 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7253 | 7214 | 7172 | 520 | 92.73c | $-299.26 | $-0.45 | needs ~833 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14985 | 1033 | 975 | 4 | 99.70c | $-125.84 | $-0.13 | needs ~1852 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11960 | 179 | 170 | 0 | 99.82c | $+28.19 | $+0.16 | needs ~1226 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14985 | 495 | 443 | 5 | 99.26c | $-170.24 | $-0.37 | needs ~802 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18351 | 3712 | 3565 | 36 | 98.94c | $+6.13 | $+0.00 | needs ~799 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11774 | 1385 | 1320 | 4 | 99.70c | $-30.94 | $-0.02 | needs ~1514 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18017 | 777 | 746 | 5 | 99.29c | $+12.62 | $+0.02 | needs ~591 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7253 | 7214 | 7111 | 520 | 92.86c | $-3634.62 | $-0.55 | needs ~903 more bets with no loss |

