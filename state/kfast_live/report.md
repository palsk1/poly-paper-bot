# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 13244 coin-windows from 2026-11-10T10:30 to 2026-12-08T04:45 UTC (1738 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **189 of 13244** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9359 | 655 | 635 | 2 | 99.66c | $-5.30 | $-0.08 | needs ~1650 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7593 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9359 | 339 | 329 | 3 | 99.23c | $-5.61 | $-0.17 | needs ~573 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11286 | 2414 | 2388 | 24 | 98.91c | $-4.33 | $-0.02 | needs ~791 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7476 | 883 | 864 | 3 | 99.72c | $-14.73 | $-0.17 | needs ~2901 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11108 | 488 | 479 | 3 | 99.09c | $+7.72 | $+0.16 | needs ~360 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4321 | 4296 | 4268 | 301 | 92.81c | $-128.06 | $-0.32 | needs ~501 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9359 | 655 | 617 | 2 | 99.67c | $-8.15 | $-0.01 | needs ~1081 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7593 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9359 | 339 | 300 | 3 | 99.23c | $-66.59 | $-0.22 | needs ~553 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11286 | 2414 | 2330 | 24 | 98.94c | $-53.80 | $-0.02 | needs ~758 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7476 | 883 | 841 | 3 | 99.72c | $-83.61 | $-0.10 | needs ~1749 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11108 | 488 | 464 | 3 | 99.11c | $+102.09 | $+0.22 | needs ~297 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4321 | 4296 | 4234 | 301 | 92.96c | $-1733.90 | $-0.44 | needs ~559 more bets with no loss |

