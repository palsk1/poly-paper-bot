# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12668 coin-windows from 2026-11-10T10:30 to 2026-12-06T23:45 UTC (1674 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **185 of 12668** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8940 | 642 | 622 | 2 | 99.66c | $-5.39 | $-0.09 | needs ~1629 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7257 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8940 | 334 | 324 | 3 | 99.23c | $-5.86 | $-0.18 | needs ~573 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10795 | 2347 | 2321 | 24 | 98.90c | $-9.28 | $-0.04 | needs ~835 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7143 | 864 | 845 | 3 | 99.71c | $-14.85 | $-0.18 | needs ~2867 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10617 | 475 | 466 | 3 | 99.07c | $+7.65 | $+0.17 | needs ~352 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4160 | 4136 | 4108 | 292 | 92.83c | $-153.67 | $-0.40 | needs ~536 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8940 | 642 | 605 | 2 | 99.66c | $-9.98 | $-0.02 | needs ~1075 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7257 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8940 | 334 | 295 | 3 | 99.22c | $-69.09 | $-0.23 | needs ~553 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10795 | 2347 | 2267 | 24 | 98.93c | $-104.72 | $-0.05 | needs ~807 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7143 | 864 | 822 | 3 | 99.72c | $-86.21 | $-0.10 | needs ~1741 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10617 | 475 | 452 | 3 | 99.09c | $+100.38 | $+0.22 | needs ~292 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4160 | 4136 | 4075 | 292 | 92.98c | $-1970.84 | $-0.52 | needs ~592 more bets with no loss |

