# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10859 coin-windows from 2026-11-10T10:30 to 2026-12-03T15:45 UTC (1473 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 10859** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7609 | 591 | 574 | 2 | 99.64c | $-5.71 | $-0.10 | needs ~1552 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6198 | 104 | 102 | 0 | 99.79c | $+1.06 | $+0.10 | needs ~2116 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7609 | 305 | 295 | 3 | 99.21c | $-7.38 | $-0.25 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9231 | 2093 | 2072 | 24 | 98.85c | $-23.55 | $-0.11 | needs ~935 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6102 | 776 | 759 | 3 | 99.70c | $-15.27 | $-0.20 | needs ~2671 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9073 | 443 | 435 | 3 | 99.02c | $+7.53 | $+0.17 | needs ~331 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3669 | 3647 | 3626 | 259 | 92.88c | $-165.67 | $-0.49 | needs ~545 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7609 | 591 | 558 | 2 | 99.65c | $-17.27 | $-0.03 | needs ~1057 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6198 | 104 | 99 | 0 | 99.80c | $+18.08 | $+0.18 | needs ~1170 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7609 | 305 | 269 | 3 | 99.20c | $-83.19 | $-0.30 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9231 | 2093 | 2023 | 24 | 98.88c | $-246.35 | $-0.12 | needs ~907 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6102 | 776 | 742 | 3 | 99.71c | $-97.40 | $-0.13 | needs ~1696 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9073 | 443 | 424 | 3 | 99.04c | $+96.65 | $+0.23 | needs ~282 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3669 | 3647 | 3596 | 259 | 93.02c | $-2019.14 | $-0.60 | needs ~593 more bets with no loss |

