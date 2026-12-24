# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20084 coin-windows from 2026-11-10T10:30 to 2026-12-24T07:15 UTC (2498 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **283 of 20084** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13843 | 927 | 901 | 4 | 99.69c | $-21.78 | $-0.24 | needs ~3034 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11070 | 154 | 151 | 0 | 99.80c | $+1.40 | $+0.09 | needs ~2326 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13843 | 458 | 448 | 5 | 99.28c | $-18.74 | $-0.42 | needs ~882 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16920 | 3440 | 3399 | 35 | 98.90c | $-13.06 | $-0.04 | needs ~994 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10882 | 1218 | 1192 | 3 | 99.72c | $-8.84 | $-0.07 | needs ~2550 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16620 | 693 | 680 | 5 | 99.22c | $-4.73 | $-0.07 | needs ~704 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6621 | 6586 | 6546 | 491 | 92.64c | $-374.80 | $-0.61 | needs ~920 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13843 | 927 | 872 | 4 | 99.70c | $-154.20 | $-0.17 | needs ~1953 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11070 | 154 | 146 | 0 | 99.81c | $+25.28 | $+0.17 | needs ~1188 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13843 | 458 | 410 | 5 | 99.28c | $-200.20 | $-0.47 | needs ~861 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16920 | 3440 | 3302 | 35 | 98.93c | $-135.82 | $-0.04 | needs ~929 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10882 | 1218 | 1156 | 3 | 99.72c | $-1.65 | $-0.00 | needs ~1410 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16620 | 693 | 662 | 5 | 99.23c | $-10.38 | $-0.02 | needs ~580 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6621 | 6586 | 6488 | 491 | 92.76c | $-4376.68 | $-0.72 | needs ~990 more bets with no loss |

