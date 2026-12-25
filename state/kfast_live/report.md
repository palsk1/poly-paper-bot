# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20534 coin-windows from 2026-11-10T10:30 to 2026-12-25T01:30 UTC (2548 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **289 of 20534** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14134 | 938 | 911 | 4 | 99.69c | $-21.75 | $-0.24 | needs ~3060 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11301 | 154 | 151 | 0 | 99.80c | $+1.40 | $+0.09 | needs ~2326 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14134 | 462 | 452 | 5 | 99.28c | $-18.54 | $-0.41 | needs ~881 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17289 | 3509 | 3467 | 35 | 98.90c | $-6.20 | $-0.02 | needs ~923 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11120 | 1240 | 1213 | 3 | 99.72c | $-8.70 | $-0.07 | needs ~2569 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16979 | 709 | 696 | 5 | 99.23c | $-4.25 | $-0.06 | needs ~706 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6774 | 6737 | 6696 | 503 | 92.65c | $-399.63 | $-0.64 | needs ~962 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14134 | 938 | 882 | 4 | 99.70c | $-152.95 | $-0.17 | needs ~1960 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11301 | 154 | 146 | 0 | 99.81c | $+25.28 | $+0.17 | needs ~1188 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14134 | 462 | 414 | 5 | 99.28c | $-198.20 | $-0.46 | needs ~861 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17289 | 3509 | 3368 | 35 | 98.93c | $-66.14 | $-0.02 | needs ~857 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11120 | 1240 | 1177 | 3 | 99.72c | $+1.47 | $+0.00 | needs ~1407 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16979 | 709 | 678 | 5 | 99.24c | $-4.36 | $-0.01 | needs ~579 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6774 | 6737 | 6638 | 503 | 92.77c | $-4627.59 | $-0.74 | needs ~1033 more bets with no loss |

