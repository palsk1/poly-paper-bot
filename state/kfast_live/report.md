# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 8906 coin-windows from 2026-11-10T10:30 to 2026-11-28T17:45 UTC (1256 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **150 of 8906** windows. Reading the Kalshi book takes about 138 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6255 | 475 | 460 | 2 | 99.64c | $-8.55 | $-0.19 | needs ~1667 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5100 | 87 | 85 | 0 | 99.80c | $+0.85 | $+0.10 | needs ~2207 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6255 | 244 | 234 | 3 | 99.20c | $-11.68 | $-0.49 | needs ~624 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7569 | 1709 | 1692 | 24 | 98.81c | $-57.17 | $-0.34 | needs ~1217 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5030 | 632 | 615 | 3 | 99.71c | $-18.79 | $-0.31 | needs ~3041 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7454 | 345 | 338 | 2 | 99.03c | $+8.91 | $+0.27 | needs ~277 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 2988 | 2972 | 2953 | 211 | 92.73c | $-92.81 | $-0.34 | needs ~399 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6255 | 475 | 447 | 2 | 99.65c | $-53.25 | $-0.12 | needs ~1170 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5100 | 87 | 82 | 0 | 99.80c | $+14.70 | $+0.18 | needs ~1213 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6255 | 244 | 212 | 3 | 99.19c | $-125.30 | $-0.57 | needs ~602 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7569 | 1709 | 1652 | 24 | 98.84c | $-576.07 | $-0.35 | needs ~1183 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5030 | 632 | 603 | 3 | 99.72c | $-142.21 | $-0.23 | needs ~1945 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7454 | 345 | 330 | 2 | 99.04c | $+107.17 | $+0.32 | needs ~235 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 2988 | 2972 | 2931 | 211 | 92.87c | $-1211.34 | $-0.44 | needs ~436 more bets with no loss |

