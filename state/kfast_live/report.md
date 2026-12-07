# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12848 coin-windows from 2026-11-10T10:30 to 2026-12-07T05:30 UTC (1694 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **186 of 12848** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9074 | 646 | 626 | 2 | 99.66c | $-5.37 | $-0.09 | needs ~1637 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7363 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9074 | 335 | 325 | 3 | 99.23c | $-5.81 | $-0.18 | needs ~573 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10952 | 2373 | 2347 | 24 | 98.90c | $-6.04 | $-0.03 | needs ~800 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7253 | 871 | 852 | 3 | 99.72c | $-14.81 | $-0.17 | needs ~2881 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10771 | 481 | 472 | 3 | 99.08c | $+7.68 | $+0.16 | needs ~356 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4206 | 4181 | 4153 | 293 | 92.83c | $-132.51 | $-0.34 | needs ~505 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9074 | 646 | 609 | 2 | 99.67c | $-9.49 | $-0.02 | needs ~1078 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7363 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9074 | 335 | 296 | 3 | 99.22c | $-68.59 | $-0.22 | needs ~553 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10952 | 2373 | 2291 | 24 | 98.93c | $-72.28 | $-0.03 | needs ~771 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7253 | 871 | 829 | 3 | 99.72c | $-85.29 | $-0.10 | needs ~1744 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10771 | 481 | 457 | 3 | 99.10c | $+101.10 | $+0.22 | needs ~294 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4206 | 4181 | 4120 | 293 | 92.98c | $-1764.59 | $-0.46 | needs ~561 more bets with no loss |

