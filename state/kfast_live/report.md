# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17078 coin-windows from 2026-11-10T10:30 to 2026-12-18T13:45 UTC (2164 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **245 of 17078** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11852 | 785 | 761 | 4 | 99.67c | $-23.46 | $-0.31 | needs ~2901 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9534 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11852 | 395 | 385 | 5 | 99.25c | $-22.06 | $-0.57 | needs ~895 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14417 | 2984 | 2950 | 30 | 98.88c | $-0.34 | $-0.00 | needs ~794 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9369 | 1046 | 1022 | 3 | 99.71c | $-11.70 | $-0.11 | needs ~2690 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14174 | 594 | 583 | 4 | 99.12c | $+4.24 | $+0.07 | needs ~462 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5636 | 5606 | 5569 | 403 | 92.65c | $-180.58 | $-0.35 | needs ~607 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11852 | 785 | 738 | 4 | 99.68c | $-180.81 | $-0.24 | needs ~1946 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9534 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11852 | 395 | 350 | 5 | 99.25c | $-232.85 | $-0.64 | needs ~871 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14417 | 2984 | 2866 | 30 | 98.91c | $-16.77 | $-0.01 | needs ~748 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9369 | 1046 | 989 | 3 | 99.72c | $-42.28 | $-0.04 | needs ~1560 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14174 | 594 | 566 | 4 | 99.14c | $+71.78 | $+0.13 | needs ~381 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5636 | 5606 | 5521 | 403 | 92.79c | $-2406.27 | $-0.47 | needs ~676 more bets with no loss |

