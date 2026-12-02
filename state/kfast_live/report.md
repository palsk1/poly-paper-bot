# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10742 coin-windows from 2026-11-10T10:30 to 2026-12-02T16:00 UTC (1460 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **176 of 10742** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7527 | 589 | 572 | 2 | 99.64c | $-5.72 | $-0.10 | needs ~1548 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6127 | 104 | 102 | 0 | 99.79c | $+1.06 | $+0.10 | needs ~2116 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7527 | 303 | 293 | 3 | 99.20c | $-7.48 | $-0.25 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9134 | 2079 | 2058 | 24 | 98.84c | $-24.91 | $-0.12 | needs ~947 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6036 | 769 | 752 | 3 | 99.70c | $-15.34 | $-0.20 | needs ~2662 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8978 | 439 | 431 | 3 | 99.01c | $+7.53 | $+0.18 | needs ~328 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3635 | 3613 | 3592 | 256 | 92.88c | $-156.98 | $-0.47 | needs ~530 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7527 | 589 | 556 | 2 | 99.65c | $-17.54 | $-0.03 | needs ~1056 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6127 | 104 | 99 | 0 | 99.80c | $+18.08 | $+0.18 | needs ~1170 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7527 | 303 | 267 | 3 | 99.20c | $-84.19 | $-0.30 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9134 | 2079 | 2009 | 24 | 98.88c | $-260.32 | $-0.13 | needs ~920 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6036 | 769 | 735 | 3 | 99.70c | $-98.67 | $-0.13 | needs ~1695 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8978 | 439 | 420 | 3 | 99.03c | $+96.29 | $+0.23 | needs ~280 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3635 | 3613 | 3562 | 256 | 93.02c | $-1928.20 | $-0.58 | needs ~577 more bets with no loss |

