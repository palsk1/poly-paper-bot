# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15656 coin-windows from 2026-11-10T10:30 to 2026-12-15T10:15 UTC (2006 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **220 of 15656** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10936 | 747 | 723 | 3 | 99.67c | $-14.16 | $-0.20 | needs ~2309 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8840 | 131 | 128 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2083 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10936 | 380 | 370 | 4 | 99.25c | $-13.20 | $-0.36 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13261 | 2794 | 2762 | 26 | 98.88c | $+19.26 | $+0.07 | needs ~558 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8694 | 997 | 974 | 3 | 99.71c | $-12.50 | $-0.13 | needs ~2727 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13044 | 566 | 556 | 3 | 99.14c | $+11.35 | $+0.21 | needs ~334 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5160 | 5134 | 5100 | 370 | 92.73c | $-213.95 | $-0.45 | needs ~649 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10936 | 747 | 703 | 3 | 99.68c | $-90.48 | $-0.13 | needs ~1526 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8840 | 131 | 125 | 0 | 99.80c | $+22.85 | $+0.18 | needs ~1139 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10936 | 380 | 338 | 4 | 99.25c | $-143.34 | $-0.41 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13261 | 2794 | 2684 | 26 | 98.91c | $+177.60 | $+0.07 | needs ~520 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8694 | 997 | 947 | 3 | 99.72c | $-53.69 | $-0.06 | needs ~1606 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13044 | 566 | 540 | 3 | 99.15c | $+143.38 | $+0.26 | needs ~261 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5160 | 5134 | 5058 | 370 | 92.87c | $-2686.29 | $-0.57 | needs ~717 more bets with no loss |

