# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25877 coin-windows from 2026-11-10T10:30 to 2027-01-02T08:30 UTC (3142 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **379 of 25877** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17686 | 1190 | 1161 | 4 | 99.68c | $-15.86 | $-0.14 | needs ~2661 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14051 | 211 | 208 | 0 | 99.80c | $+2.10 | $+0.10 | needs ~2067 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17686 | 582 | 571 | 5 | 99.26c | $-9.28 | $-0.16 | needs ~727 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21708 | 4223 | 4179 | 40 | 98.90c | $+12.59 | $+0.03 | needs ~789 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13817 | 1603 | 1575 | 4 | 99.71c | $-10.87 | $-0.07 | needs ~2723 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21332 | 911 | 897 | 6 | 99.31c | $-8.28 | $-0.09 | needs ~919 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8495 | 8449 | 8404 | 614 | 92.76c | $-416.05 | $-0.53 | needs ~1040 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17686 | 1190 | 1128 | 4 | 99.69c | $-75.65 | $-0.07 | needs ~1628 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14051 | 211 | 200 | 0 | 99.80c | $+36.99 | $+0.18 | needs ~1052 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17686 | 582 | 524 | 5 | 99.26c | $-107.16 | $-0.20 | needs ~705 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21708 | 4223 | 4055 | 40 | 98.93c | $+137.30 | $+0.03 | needs ~688 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13817 | 1603 | 1535 | 4 | 99.71c | $+8.65 | $+0.01 | needs ~1439 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21332 | 911 | 878 | 6 | 99.32c | $-29.66 | $-0.03 | needs ~730 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8495 | 8449 | 8333 | 614 | 92.87c | $-4865.94 | $-0.62 | needs ~1117 more bets with no loss |

