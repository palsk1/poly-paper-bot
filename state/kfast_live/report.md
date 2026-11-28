# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 8951 coin-windows from 2026-11-10T10:30 to 2026-11-28T19:00 UTC (1261 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **151 of 8951** windows. Reading the Kalshi book takes about 138 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6286 | 476 | 461 | 2 | 99.64c | $-8.55 | $-0.19 | needs ~1670 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5125 | 87 | 85 | 0 | 99.80c | $+0.85 | $+0.10 | needs ~2207 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6286 | 245 | 235 | 3 | 99.20c | $-11.63 | $-0.49 | needs ~624 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7607 | 1719 | 1702 | 24 | 98.81c | $-56.38 | $-0.33 | needs ~1212 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5055 | 633 | 616 | 3 | 99.71c | $-18.79 | $-0.30 | needs ~3046 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7492 | 349 | 342 | 2 | 99.04c | $+8.97 | $+0.26 | needs ~279 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3003 | 2987 | 2968 | 211 | 92.74c | $-86.71 | $-0.31 | needs ~391 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6286 | 476 | 448 | 2 | 99.65c | $-53.16 | $-0.12 | needs ~1171 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5125 | 87 | 82 | 0 | 99.80c | $+14.70 | $+0.18 | needs ~1213 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6286 | 245 | 213 | 3 | 99.19c | $-124.80 | $-0.57 | needs ~602 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7607 | 1719 | 1661 | 24 | 98.84c | $-569.19 | $-0.34 | needs ~1179 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5055 | 633 | 604 | 3 | 99.72c | $-142.12 | $-0.23 | needs ~1947 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7492 | 349 | 334 | 2 | 99.05c | $+108.00 | $+0.32 | needs ~236 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3003 | 2987 | 2945 | 211 | 92.88c | $-1152.49 | $-0.42 | needs ~427 more bets with no loss |

