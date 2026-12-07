# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12785 coin-windows from 2026-11-10T10:30 to 2026-12-07T03:00 UTC (1687 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **186 of 12785** windows. Reading the Kalshi book takes about 142 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9025 | 643 | 623 | 2 | 99.66c | $-5.39 | $-0.09 | needs ~1632 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7325 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9025 | 334 | 324 | 3 | 99.23c | $-5.86 | $-0.18 | needs ~573 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10894 | 2360 | 2334 | 24 | 98.89c | $-7.02 | $-0.03 | needs ~809 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7213 | 869 | 850 | 3 | 99.72c | $-14.85 | $-0.17 | needs ~2884 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10714 | 479 | 470 | 3 | 99.08c | $+7.65 | $+0.16 | needs ~355 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4191 | 4167 | 4139 | 292 | 92.83c | $-132.26 | $-0.34 | needs ~504 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9025 | 643 | 606 | 2 | 99.66c | $-9.89 | $-0.02 | needs ~1076 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7325 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9025 | 334 | 295 | 3 | 99.22c | $-69.09 | $-0.23 | needs ~553 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10894 | 2360 | 2280 | 24 | 98.93c | $-81.76 | $-0.04 | needs ~780 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7213 | 869 | 827 | 3 | 99.72c | $-85.76 | $-0.10 | needs ~1746 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10714 | 479 | 455 | 3 | 99.10c | $+100.71 | $+0.22 | needs ~294 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4191 | 4167 | 4106 | 292 | 92.98c | $-1760.30 | $-0.46 | needs ~560 more bets with no loss |

