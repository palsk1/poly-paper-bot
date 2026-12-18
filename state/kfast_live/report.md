# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17096 coin-windows from 2026-11-10T10:30 to 2026-12-18T14:15 UTC (2166 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **245 of 17096** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11860 | 787 | 763 | 4 | 99.68c | $-23.43 | $-0.31 | needs ~2902 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9539 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11860 | 395 | 385 | 5 | 99.25c | $-22.06 | $-0.57 | needs ~895 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14428 | 2988 | 2954 | 30 | 98.88c | $-0.16 | $-0.00 | needs ~793 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9374 | 1046 | 1022 | 3 | 99.71c | $-11.70 | $-0.11 | needs ~2690 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14186 | 595 | 584 | 4 | 99.12c | $+4.27 | $+0.07 | needs ~463 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5647 | 5617 | 5580 | 403 | 92.65c | $-173.98 | $-0.33 | needs ~597 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11860 | 787 | 740 | 4 | 99.68c | $-180.36 | $-0.24 | needs ~1945 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9539 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11860 | 395 | 350 | 5 | 99.25c | $-232.85 | $-0.64 | needs ~871 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14428 | 2988 | 2870 | 30 | 98.91c | $-14.74 | $-0.01 | needs ~747 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9374 | 1046 | 989 | 3 | 99.72c | $-42.28 | $-0.04 | needs ~1560 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14186 | 595 | 567 | 4 | 99.14c | $+72.04 | $+0.13 | needs ~381 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5647 | 5617 | 5532 | 403 | 92.79c | $-2341.13 | $-0.45 | needs ~666 more bets with no loss |

