# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21650 coin-windows from 2026-11-10T10:30 to 2026-12-26T18:00 UTC (2672 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **314 of 21650** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14854 | 1016 | 988 | 4 | 99.70c | $-20.65 | $-0.21 | needs ~3073 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11859 | 177 | 174 | 0 | 99.81c | $+1.47 | $+0.08 | needs ~2545 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14854 | 486 | 475 | 5 | 99.27c | $-16.77 | $-0.35 | needs ~850 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18193 | 3677 | 3634 | 36 | 98.91c | $-2.51 | $-0.01 | needs ~904 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11674 | 1362 | 1335 | 4 | 99.69c | $-13.25 | $-0.10 | needs ~2631 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17864 | 769 | 756 | 5 | 99.27c | $-3.30 | $-0.04 | needs ~736 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7195 | 7157 | 7115 | 519 | 92.72c | $-316.77 | $-0.48 | needs ~856 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14854 | 1016 | 958 | 4 | 99.70c | $-135.78 | $-0.14 | needs ~1926 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11859 | 177 | 168 | 0 | 99.82c | $+27.92 | $+0.16 | needs ~1225 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14854 | 486 | 434 | 5 | 99.27c | $-181.32 | $-0.40 | needs ~830 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18193 | 3677 | 3530 | 36 | 98.94c | $-24.46 | $-0.01 | needs ~829 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11674 | 1362 | 1298 | 4 | 99.70c | $-34.20 | $-0.03 | needs ~1515 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17864 | 769 | 738 | 5 | 99.28c | $+9.85 | $+0.01 | needs ~592 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7195 | 7157 | 7056 | 519 | 92.84c | $-3810.77 | $-0.58 | needs ~928 more bets with no loss |

