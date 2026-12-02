# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10652 coin-windows from 2026-11-10T10:30 to 2026-12-02T13:30 UTC (1450 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **175 of 10652** windows. Reading the Kalshi book takes about 142 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7473 | 587 | 570 | 2 | 99.64c | $-5.75 | $-0.10 | needs ~1547 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6086 | 104 | 102 | 0 | 99.79c | $+1.06 | $+0.10 | needs ~2116 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7473 | 303 | 293 | 3 | 99.20c | $-7.48 | $-0.25 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9064 | 2067 | 2046 | 24 | 98.84c | $-25.52 | $-0.13 | needs ~950 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5995 | 767 | 750 | 3 | 99.70c | $-15.34 | $-0.20 | needs ~2655 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8910 | 438 | 430 | 3 | 99.05c | $+5.74 | $+0.13 | needs ~366 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3601 | 3579 | 3558 | 247 | 92.90c | $-97.16 | $-0.29 | needs ~437 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7473 | 587 | 555 | 2 | 99.65c | $-17.92 | $-0.03 | needs ~1058 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6086 | 104 | 99 | 0 | 99.80c | $+18.08 | $+0.18 | needs ~1170 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7473 | 303 | 267 | 3 | 99.20c | $-84.19 | $-0.30 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9064 | 2067 | 1997 | 24 | 98.87c | $-266.47 | $-0.13 | needs ~922 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5995 | 767 | 734 | 3 | 99.70c | $-98.85 | $-0.13 | needs ~1693 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8910 | 438 | 419 | 3 | 99.07c | $+80.44 | $+0.19 | needs ~309 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3601 | 3579 | 3530 | 247 | 93.04c | $-1324.25 | $-0.40 | needs ~483 more bets with no loss |

