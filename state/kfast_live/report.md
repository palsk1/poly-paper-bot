# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10769 coin-windows from 2026-11-10T10:30 to 2026-12-02T16:45 UTC (1463 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **176 of 10769** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7547 | 590 | 573 | 2 | 99.64c | $-5.72 | $-0.10 | needs ~1551 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6142 | 104 | 102 | 0 | 99.79c | $+1.06 | $+0.10 | needs ~2116 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7547 | 303 | 293 | 3 | 99.20c | $-7.48 | $-0.25 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9158 | 2082 | 2061 | 24 | 98.85c | $-24.81 | $-0.12 | needs ~947 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6053 | 770 | 753 | 3 | 99.70c | $-15.34 | $-0.20 | needs ~2666 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9002 | 440 | 432 | 3 | 99.01c | $+7.53 | $+0.18 | needs ~329 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3642 | 3620 | 3599 | 258 | 92.88c | $-173.38 | $-0.52 | needs ~556 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7547 | 590 | 557 | 2 | 99.65c | $-17.45 | $-0.03 | needs ~1057 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6142 | 104 | 99 | 0 | 99.80c | $+18.08 | $+0.18 | needs ~1170 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7547 | 303 | 267 | 3 | 99.20c | $-84.19 | $-0.30 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9158 | 2082 | 2012 | 24 | 98.88c | $-259.28 | $-0.13 | needs ~920 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6053 | 770 | 736 | 3 | 99.70c | $-98.58 | $-0.13 | needs ~1696 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9002 | 440 | 421 | 3 | 99.03c | $+96.38 | $+0.23 | needs ~280 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3642 | 3620 | 3569 | 258 | 93.02c | $-2094.99 | $-0.63 | needs ~604 more bets with no loss |

