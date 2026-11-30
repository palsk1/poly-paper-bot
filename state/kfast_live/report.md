# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9887 coin-windows from 2026-11-10T10:30 to 2026-11-30T05:15 UTC (1365 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **168 of 9887** windows. Reading the Kalshi book takes about 142 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6943 | 549 | 533 | 2 | 99.64c | $-6.55 | $-0.12 | needs ~1566 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5646 | 98 | 96 | 0 | 99.79c | $+1.04 | $+0.11 | needs ~2032 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6943 | 292 | 282 | 3 | 99.21c | $-8.49 | $-0.30 | needs ~596 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8404 | 1933 | 1914 | 24 | 98.85c | $-40.03 | $-0.21 | needs ~1094 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5574 | 731 | 714 | 3 | 99.71c | $-16.90 | $-0.24 | needs ~2916 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8275 | 414 | 406 | 3 | 99.01c | $+5.20 | $+0.13 | needs ~356 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3344 | 3324 | 3304 | 233 | 92.84c | $-106.04 | $-0.34 | needs ~438 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6943 | 549 | 518 | 2 | 99.65c | $-28.46 | $-0.05 | needs ~1082 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5646 | 98 | 93 | 0 | 99.80c | $+17.36 | $+0.18 | needs ~1149 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6943 | 292 | 257 | 3 | 99.20c | $-93.74 | $-0.35 | needs ~574 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8404 | 1933 | 1870 | 24 | 98.87c | $-402.49 | $-0.22 | needs ~1055 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5574 | 731 | 698 | 3 | 99.72c | $-116.89 | $-0.17 | needs ~1840 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8275 | 414 | 396 | 3 | 99.03c | $+73.95 | $+0.19 | needs ~304 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3344 | 3324 | 3277 | 233 | 92.97c | $-1379.81 | $-0.45 | needs ~479 more bets with no loss |

