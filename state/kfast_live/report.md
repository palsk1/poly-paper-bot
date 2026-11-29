# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9284 coin-windows from 2026-11-10T10:30 to 2026-11-29T07:00 UTC (1298 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **160 of 9284** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6499 | 513 | 498 | 2 | 99.63c | $-7.08 | $-0.14 | needs ~1541 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5283 | 94 | 92 | 0 | 99.79c | $+1.04 | $+0.11 | needs ~1947 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6499 | 279 | 269 | 3 | 99.21c | $-9.27 | $-0.34 | needs ~600 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7880 | 1820 | 1802 | 24 | 98.83c | $-49.54 | $-0.28 | needs ~1173 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5212 | 671 | 654 | 3 | 99.71c | $-17.91 | $-0.27 | needs ~2950 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7761 | 388 | 380 | 3 | 98.98c | $+4.25 | $+0.11 | needs ~353 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3154 | 3135 | 3116 | 221 | 92.82c | $-107.53 | $-0.37 | needs ~432 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6499 | 513 | 484 | 2 | 99.64c | $-36.50 | $-0.07 | needs ~1085 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5283 | 94 | 89 | 0 | 99.79c | $+17.00 | $+0.19 | needs ~1125 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6499 | 279 | 244 | 3 | 99.20c | $-101.75 | $-0.40 | needs ~579 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7880 | 1820 | 1760 | 24 | 98.86c | $-499.47 | $-0.28 | needs ~1137 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5212 | 671 | 641 | 3 | 99.72c | $-131.23 | $-0.20 | needs ~1889 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7761 | 388 | 372 | 3 | 99.00c | $+62.91 | $+0.17 | needs ~306 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3154 | 3135 | 3091 | 221 | 92.95c | $-1369.62 | $-0.47 | needs ~470 more bets with no loss |

