# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17690 coin-windows from 2026-11-10T10:30 to 2026-12-19T17:45 UTC (2232 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **255 of 17690** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12257 | 810 | 786 | 4 | 99.68c | $-23.13 | $-0.29 | needs ~2922 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9859 | 145 | 142 | 0 | 99.77c | $+1.75 | $+0.12 | needs ~1722 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12257 | 411 | 401 | 5 | 99.25c | $-21.13 | $-0.53 | needs ~889 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14925 | 3074 | 3038 | 31 | 98.88c | $-3.65 | $-0.01 | needs ~843 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9684 | 1085 | 1060 | 3 | 99.71c | $-11.07 | $-0.10 | needs ~2660 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14677 | 613 | 601 | 4 | 99.14c | $+4.61 | $+0.08 | needs ~467 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5823 | 5791 | 5754 | 425 | 92.59c | $-239.20 | $-0.45 | needs ~695 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12257 | 810 | 758 | 4 | 99.68c | $-175.77 | $-0.23 | needs ~1939 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9859 | 145 | 136 | 0 | 99.78c | $+28.03 | $+0.20 | needs ~990 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12257 | 411 | 366 | 5 | 99.25c | $-223.46 | $-0.59 | needs ~866 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14925 | 3074 | 2951 | 31 | 98.91c | $-49.17 | $-0.02 | needs ~794 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9684 | 1085 | 1022 | 3 | 99.72c | $-33.69 | $-0.03 | needs ~1527 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14677 | 613 | 584 | 4 | 99.16c | $+76.68 | $+0.13 | needs ~382 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5823 | 5791 | 5698 | 425 | 92.72c | $-3008.86 | $-0.56 | needs ~762 more bets with no loss |

