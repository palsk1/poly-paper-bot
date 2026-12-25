# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20642 coin-windows from 2026-11-10T10:30 to 2026-12-25T04:30 UTC (2560 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **289 of 20642** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14202 | 942 | 915 | 4 | 99.69c | $-21.73 | $-0.24 | needs ~3069 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11355 | 154 | 151 | 0 | 99.80c | $+1.40 | $+0.09 | needs ~2326 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14202 | 464 | 454 | 5 | 99.28c | $-18.44 | $-0.41 | needs ~881 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17381 | 3529 | 3487 | 35 | 98.90c | $-5.21 | $-0.02 | needs ~916 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11173 | 1251 | 1224 | 3 | 99.72c | $-8.66 | $-0.07 | needs ~2585 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17068 | 713 | 700 | 5 | 99.23c | $-4.22 | $-0.06 | needs ~709 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6811 | 6774 | 6733 | 504 | 92.66c | $-391.97 | $-0.62 | needs ~953 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14202 | 942 | 885 | 4 | 99.70c | $-152.47 | $-0.17 | needs ~1962 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11355 | 154 | 146 | 0 | 99.81c | $+25.28 | $+0.17 | needs ~1188 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14202 | 464 | 416 | 5 | 99.28c | $-197.20 | $-0.46 | needs ~861 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17381 | 3529 | 3388 | 35 | 98.93c | $-55.80 | $-0.02 | needs ~849 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11173 | 1251 | 1188 | 3 | 99.73c | $+2.76 | $+0.00 | needs ~1409 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17068 | 713 | 682 | 5 | 99.24c | $-3.73 | $-0.01 | needs ~581 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6811 | 6774 | 6674 | 504 | 92.79c | $-4551.66 | $-0.73 | needs ~1023 more bets with no loss |

