# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20444 coin-windows from 2026-11-10T10:30 to 2026-12-24T21:00 UTC (2538 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **288 of 20444** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14077 | 937 | 910 | 4 | 99.69c | $-21.76 | $-0.24 | needs ~3059 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11253 | 154 | 151 | 0 | 99.80c | $+1.40 | $+0.09 | needs ~2326 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14077 | 462 | 452 | 5 | 99.28c | $-18.54 | $-0.41 | needs ~881 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17213 | 3493 | 3451 | 35 | 98.90c | $-7.10 | $-0.02 | needs ~930 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11073 | 1231 | 1204 | 3 | 99.72c | $-8.76 | $-0.07 | needs ~2560 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16907 | 704 | 691 | 5 | 99.22c | $-4.30 | $-0.06 | needs ~702 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6742 | 6706 | 6665 | 499 | 92.64c | $-374.87 | $-0.60 | needs ~923 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14077 | 937 | 881 | 4 | 99.70c | $-153.13 | $-0.17 | needs ~1960 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11253 | 154 | 146 | 0 | 99.81c | $+25.28 | $+0.17 | needs ~1188 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14077 | 462 | 414 | 5 | 99.28c | $-198.20 | $-0.46 | needs ~861 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17213 | 3493 | 3352 | 35 | 98.93c | $-75.59 | $-0.02 | needs ~864 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11073 | 1231 | 1168 | 3 | 99.72c | $+0.19 | $+0.00 | needs ~1408 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16907 | 704 | 673 | 5 | 99.24c | $-5.27 | $-0.01 | needs ~577 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6742 | 6706 | 6607 | 499 | 92.77c | $-4380.82 | $-0.71 | needs ~994 more bets with no loss |

