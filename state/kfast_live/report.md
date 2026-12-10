# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14162 coin-windows from 2026-11-10T10:30 to 2026-12-10T07:45 UTC (1840 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **197 of 14162** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9950 | 675 | 655 | 2 | 99.66c | $-5.09 | $-0.08 | needs ~1669 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8057 | 109 | 107 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2220 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9950 | 347 | 337 | 3 | 99.24c | $-5.19 | $-0.15 | needs ~571 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12038 | 2534 | 2506 | 24 | 98.91c | $+5.60 | $+0.02 | needs ~694 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7920 | 900 | 878 | 3 | 99.72c | $-14.72 | $-0.17 | needs ~2943 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11845 | 505 | 496 | 3 | 99.12c | $+7.83 | $+0.16 | needs ~371 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4622 | 4596 | 4566 | 323 | 92.77c | $-128.16 | $-0.30 | needs ~508 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9950 | 675 | 637 | 2 | 99.67c | $-4.74 | $-0.01 | needs ~1085 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8057 | 109 | 104 | 0 | 99.81c | $+18.53 | $+0.18 | needs ~1196 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9950 | 347 | 307 | 3 | 99.23c | $-62.70 | $-0.20 | needs ~551 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12038 | 2534 | 2443 | 24 | 98.95c | $+41.49 | $+0.02 | needs ~662 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7920 | 900 | 854 | 3 | 99.73c | $-82.16 | $-0.10 | needs ~1755 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11845 | 505 | 481 | 3 | 99.13c | $+104.52 | $+0.21 | needs ~303 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4622 | 4596 | 4530 | 323 | 92.92c | $-1775.48 | $-0.42 | needs ~570 more bets with no loss |

