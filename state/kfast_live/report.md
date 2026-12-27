# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22271 coin-windows from 2026-11-10T10:30 to 2026-12-27T15:00 UTC (2741 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **323 of 22271** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15254 | 1062 | 1034 | 4 | 99.68c | $-18.50 | $-0.18 | needs ~2788 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12156 | 189 | 186 | 0 | 99.82c | $+1.53 | $+0.08 | needs ~2607 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15254 | 506 | 495 | 5 | 99.25c | $-14.19 | $-0.29 | needs ~786 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18702 | 3783 | 3740 | 36 | 98.91c | $+8.11 | $+0.02 | needs ~795 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11970 | 1436 | 1408 | 4 | 99.70c | $-12.15 | $-0.09 | needs ~2609 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18362 | 801 | 788 | 5 | 99.27c | $-1.79 | $-0.02 | needs ~719 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7420 | 7380 | 7338 | 531 | 92.76c | $-313.15 | $-0.46 | needs ~861 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15254 | 1062 | 1004 | 4 | 99.69c | $-111.04 | $-0.11 | needs ~1755 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12156 | 189 | 180 | 0 | 99.82c | $+29.54 | $+0.16 | needs ~1230 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15254 | 506 | 453 | 5 | 99.25c | $-155.77 | $-0.33 | needs ~765 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18702 | 3783 | 3633 | 36 | 98.93c | $+83.35 | $+0.02 | needs ~717 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11970 | 1436 | 1371 | 4 | 99.70c | $-17.57 | $-0.01 | needs ~1468 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18362 | 801 | 770 | 5 | 99.29c | $+27.21 | $+0.04 | needs ~571 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7420 | 7380 | 7276 | 531 | 92.88c | $-3784.74 | $-0.56 | needs ~933 more bets with no loss |

