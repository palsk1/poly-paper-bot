# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23126 coin-windows from 2026-11-10T10:30 to 2026-12-29T04:45 UTC (2836 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **336 of 23126** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15834 | 1099 | 1071 | 4 | 99.69c | $-17.98 | $-0.17 | needs ~2795 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12620 | 197 | 194 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2663 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15834 | 526 | 515 | 5 | 99.26c | $-13.14 | $-0.25 | needs ~779 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19417 | 3903 | 3860 | 38 | 98.91c | $-0.31 | $-0.00 | needs ~903 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12421 | 1481 | 1453 | 4 | 99.70c | $-11.72 | $-0.08 | needs ~2629 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19062 | 833 | 820 | 5 | 99.29c | $-1.48 | $-0.02 | needs ~738 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7682 | 7640 | 7597 | 557 | 92.78c | $-410.05 | $-0.58 | needs ~1015 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15834 | 1099 | 1040 | 4 | 99.69c | $-103.12 | $-0.10 | needs ~1741 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12620 | 197 | 187 | 0 | 99.82c | $+30.49 | $+0.16 | needs ~1235 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15834 | 526 | 470 | 5 | 99.26c | $-145.69 | $-0.30 | needs ~758 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19417 | 3903 | 3749 | 38 | 98.93c | $+1.28 | $+0.00 | needs ~817 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12421 | 1481 | 1416 | 4 | 99.70c | $-9.76 | $-0.01 | needs ~1457 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19062 | 833 | 802 | 5 | 99.31c | $+32.74 | $+0.04 | needs ~581 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7682 | 7640 | 7533 | 557 | 92.90c | $-4760.07 | $-0.67 | needs ~1089 more bets with no loss |

