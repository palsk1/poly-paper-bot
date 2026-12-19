# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17780 coin-windows from 2026-11-10T10:30 to 2026-12-19T23:15 UTC (2242 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **252 of 17780** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12317 | 824 | 798 | 4 | 99.68c | $-23.29 | $-0.29 | needs ~3002 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9901 | 143 | 139 | 0 | 99.80c | $+1.33 | $+0.10 | needs ~2260 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12317 | 417 | 407 | 5 | 99.27c | $-21.15 | $-0.52 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14999 | 3093 | 3056 | 31 | 98.89c | $-3.21 | $-0.01 | needs ~842 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9726 | 1090 | 1065 | 3 | 99.71c | $-10.98 | $-0.10 | needs ~2655 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14750 | 619 | 607 | 4 | 99.15c | $+4.65 | $+0.08 | needs ~471 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5866 | 5834 | 5796 | 427 | 92.63c | $-252.52 | $-0.47 | needs ~718 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12317 | 824 | 771 | 4 | 99.69c | $-176.40 | $-0.23 | needs ~1976 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9901 | 143 | 134 | 0 | 99.81c | $+23.75 | $+0.18 | needs ~1169 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12317 | 417 | 372 | 5 | 99.26c | $-223.57 | $-0.58 | needs ~881 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14999 | 3093 | 2968 | 31 | 98.92c | $-44.35 | $-0.01 | needs ~792 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9726 | 1090 | 1030 | 3 | 99.72c | $-32.22 | $-0.03 | needs ~1523 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14750 | 619 | 589 | 4 | 99.16c | $+77.55 | $+0.13 | needs ~384 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5866 | 5834 | 5742 | 427 | 92.77c | $-3142.64 | $-0.58 | needs ~787 more bets with no loss |

