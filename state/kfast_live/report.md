# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12803 coin-windows from 2026-11-10T10:30 to 2026-12-07T04:15 UTC (1689 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **186 of 12803** windows. Reading the Kalshi book takes about 142 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9042 | 646 | 626 | 2 | 99.66c | $-5.37 | $-0.09 | needs ~1637 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7338 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9042 | 335 | 325 | 3 | 99.23c | $-5.81 | $-0.18 | needs ~573 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10913 | 2368 | 2342 | 24 | 98.90c | $-6.40 | $-0.03 | needs ~803 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7227 | 870 | 851 | 3 | 99.72c | $-14.82 | $-0.17 | needs ~2880 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10732 | 480 | 471 | 3 | 99.08c | $+7.66 | $+0.16 | needs ~355 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4195 | 4171 | 4143 | 292 | 92.84c | $-131.69 | $-0.34 | needs ~503 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9042 | 646 | 609 | 2 | 99.67c | $-9.49 | $-0.02 | needs ~1078 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7338 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9042 | 335 | 296 | 3 | 99.22c | $-68.59 | $-0.22 | needs ~553 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10913 | 2368 | 2286 | 24 | 98.93c | $-76.11 | $-0.03 | needs ~774 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7227 | 870 | 828 | 3 | 99.72c | $-85.47 | $-0.10 | needs ~1744 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10732 | 480 | 456 | 3 | 99.10c | $+100.89 | $+0.22 | needs ~294 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4195 | 4171 | 4110 | 292 | 92.98c | $-1755.41 | $-0.46 | needs ~560 more bets with no loss |

