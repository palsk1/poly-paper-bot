# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20102 coin-windows from 2026-11-10T10:30 to 2026-12-24T07:45 UTC (2500 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **283 of 20102** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13858 | 928 | 902 | 4 | 99.69c | $-21.77 | $-0.24 | needs ~3035 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11081 | 154 | 151 | 0 | 99.80c | $+1.40 | $+0.09 | needs ~2326 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13858 | 460 | 450 | 5 | 99.28c | $-18.64 | $-0.41 | needs ~882 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16936 | 3444 | 3403 | 35 | 98.90c | $-12.98 | $-0.04 | needs ~994 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10893 | 1218 | 1192 | 3 | 99.72c | $-8.84 | $-0.07 | needs ~2550 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16635 | 693 | 680 | 5 | 99.22c | $-4.73 | $-0.07 | needs ~704 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6625 | 6590 | 6550 | 491 | 92.64c | $-373.13 | $-0.61 | needs ~918 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13858 | 928 | 873 | 4 | 99.70c | $-154.02 | $-0.17 | needs ~1954 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11081 | 154 | 146 | 0 | 99.81c | $+25.28 | $+0.17 | needs ~1188 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13858 | 460 | 412 | 5 | 99.28c | $-199.20 | $-0.47 | needs ~861 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16936 | 3444 | 3306 | 35 | 98.93c | $-134.87 | $-0.04 | needs ~929 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10893 | 1218 | 1156 | 3 | 99.72c | $-1.65 | $-0.00 | needs ~1410 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16635 | 693 | 662 | 5 | 99.23c | $-10.38 | $-0.02 | needs ~580 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6625 | 6590 | 6492 | 491 | 92.76c | $-4360.31 | $-0.72 | needs ~988 more bets with no loss |

