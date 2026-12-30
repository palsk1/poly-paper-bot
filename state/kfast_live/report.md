# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24098 coin-windows from 2026-11-10T10:30 to 2026-12-30T15:00 UTC (2944 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **353 of 24098** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16440 | 1134 | 1106 | 4 | 99.69c | $-17.38 | $-0.16 | needs ~2780 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13075 | 200 | 197 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2686 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16440 | 543 | 532 | 5 | 99.26c | $-12.13 | $-0.23 | needs ~769 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20187 | 4023 | 3980 | 40 | 98.91c | $-8.76 | $-0.02 | needs ~1010 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12872 | 1524 | 1496 | 4 | 99.70c | $-11.43 | $-0.08 | needs ~2666 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19817 | 861 | 847 | 6 | 99.29c | $-10.12 | $-0.12 | needs ~932 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8015 | 7970 | 7926 | 587 | 92.76c | $-477.41 | $-0.65 | needs ~1123 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16440 | 1134 | 1073 | 4 | 99.69c | $-94.80 | $-0.09 | needs ~1717 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13075 | 200 | 189 | 0 | 99.82c | $+30.78 | $+0.16 | needs ~1236 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16440 | 543 | 485 | 5 | 99.26c | $-135.92 | $-0.27 | needs ~747 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20187 | 4023 | 3865 | 40 | 98.93c | $-80.75 | $-0.02 | needs ~917 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12872 | 1524 | 1457 | 4 | 99.71c | $-3.43 | $-0.00 | needs ~1452 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19817 | 861 | 828 | 6 | 99.31c | $-51.79 | $-0.06 | needs ~750 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8015 | 7970 | 7856 | 587 | 92.88c | $-5453.69 | $-0.74 | needs ~1196 more bets with no loss |

