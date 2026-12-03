# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10904 coin-windows from 2026-11-10T10:30 to 2026-12-03T17:00 UTC (1478 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 10904** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7637 | 594 | 577 | 2 | 99.64c | $-5.71 | $-0.10 | needs ~1560 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6213 | 104 | 102 | 0 | 99.79c | $+1.06 | $+0.10 | needs ~2116 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7637 | 306 | 296 | 3 | 99.21c | $-7.33 | $-0.25 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9266 | 2102 | 2080 | 24 | 98.85c | $-23.05 | $-0.11 | needs ~931 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6118 | 778 | 761 | 3 | 99.70c | $-15.27 | $-0.20 | needs ~2678 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9108 | 445 | 437 | 3 | 99.02c | $+7.53 | $+0.17 | needs ~333 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3688 | 3666 | 3645 | 260 | 92.88c | $-162.05 | $-0.48 | needs ~540 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7637 | 594 | 561 | 2 | 99.65c | $-17.00 | $-0.03 | needs ~1060 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6213 | 104 | 99 | 0 | 99.80c | $+18.08 | $+0.18 | needs ~1170 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7637 | 306 | 270 | 3 | 99.20c | $-82.69 | $-0.30 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9266 | 2102 | 2031 | 24 | 98.88c | $-241.44 | $-0.12 | needs ~903 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6118 | 778 | 744 | 3 | 99.71c | $-97.22 | $-0.13 | needs ~1698 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9108 | 445 | 426 | 3 | 99.04c | $+96.83 | $+0.23 | needs ~283 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3688 | 3666 | 3615 | 260 | 93.02c | $-1983.25 | $-0.58 | needs ~588 more bets with no loss |

