# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14297 coin-windows from 2026-11-10T10:30 to 2026-12-10T21:30 UTC (1855 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **197 of 14297** windows. Reading the Kalshi book takes about 146 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10029 | 679 | 659 | 2 | 99.67c | $-5.08 | $-0.08 | needs ~1677 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8112 | 109 | 107 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2220 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10029 | 348 | 338 | 3 | 99.24c | $-5.14 | $-0.15 | needs ~571 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12150 | 2568 | 2540 | 24 | 98.92c | $+8.09 | $+0.03 | needs ~670 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7973 | 904 | 882 | 3 | 99.72c | $-14.67 | $-0.17 | needs ~2944 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11952 | 508 | 498 | 3 | 99.12c | $+7.83 | $+0.16 | needs ~373 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4677 | 4651 | 4621 | 331 | 92.78c | $-174.38 | $-0.40 | needs ~581 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10029 | 679 | 641 | 2 | 99.67c | $-4.29 | $-0.01 | needs ~1088 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8112 | 109 | 104 | 0 | 99.81c | $+18.53 | $+0.18 | needs ~1196 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10029 | 348 | 308 | 3 | 99.23c | $-62.20 | $-0.20 | needs ~551 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12150 | 2568 | 2476 | 24 | 98.95c | $+67.10 | $+0.03 | needs ~638 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7973 | 904 | 858 | 3 | 99.73c | $-81.35 | $-0.09 | needs ~1753 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11952 | 508 | 483 | 3 | 99.14c | $+104.70 | $+0.21 | needs ~304 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4677 | 4651 | 4584 | 331 | 92.93c | $-2247.61 | $-0.52 | needs ~644 more bets with no loss |

