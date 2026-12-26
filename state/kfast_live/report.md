# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21695 coin-windows from 2026-11-10T10:30 to 2026-12-26T19:15 UTC (2677 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **314 of 21695** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14891 | 1020 | 992 | 4 | 99.70c | $-20.55 | $-0.21 | needs ~3064 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11888 | 177 | 174 | 0 | 99.81c | $+1.47 | $+0.08 | needs ~2545 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14891 | 488 | 477 | 5 | 99.28c | $-16.67 | $-0.35 | needs ~850 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18235 | 3684 | 3641 | 36 | 98.91c | $-2.29 | $-0.01 | needs ~903 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11704 | 1370 | 1343 | 4 | 99.69c | $-13.20 | $-0.10 | needs ~2639 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17906 | 770 | 757 | 5 | 99.27c | $-3.30 | $-0.04 | needs ~737 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7204 | 7166 | 7124 | 519 | 92.72c | $-315.74 | $-0.48 | needs ~855 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14891 | 1020 | 962 | 4 | 99.70c | $-134.50 | $-0.14 | needs ~1920 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11888 | 177 | 168 | 0 | 99.82c | $+27.92 | $+0.16 | needs ~1225 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14891 | 488 | 436 | 5 | 99.27c | $-180.27 | $-0.40 | needs ~829 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18235 | 3684 | 3537 | 36 | 98.94c | $-21.98 | $-0.01 | needs ~827 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11704 | 1370 | 1306 | 4 | 99.70c | $-33.02 | $-0.02 | needs ~1515 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17906 | 770 | 739 | 5 | 99.28c | $+9.94 | $+0.01 | needs ~592 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7204 | 7166 | 7065 | 519 | 92.85c | $-3799.95 | $-0.57 | needs ~927 more bets with no loss |

