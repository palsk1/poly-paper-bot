# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17717 coin-windows from 2026-11-10T10:30 to 2026-12-19T21:30 UTC (2235 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **252 of 17717** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12277 | 815 | 790 | 4 | 99.68c | $-23.42 | $-0.30 | needs ~3002 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9873 | 141 | 138 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12277 | 413 | 403 | 5 | 99.27c | $-21.39 | $-0.53 | needs ~905 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14949 | 3078 | 3041 | 31 | 98.88c | $-3.70 | $-0.01 | needs ~844 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9697 | 1086 | 1061 | 3 | 99.71c | $-11.01 | $-0.10 | needs ~2651 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14701 | 616 | 604 | 4 | 99.14c | $+4.62 | $+0.08 | needs ~469 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5837 | 5805 | 5767 | 426 | 92.61c | $-253.58 | $-0.47 | needs ~718 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12277 | 815 | 763 | 4 | 99.69c | $-178.32 | $-0.23 | needs ~1981 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9873 | 141 | 133 | 0 | 99.81c | $+23.67 | $+0.18 | needs ~1165 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12277 | 413 | 368 | 5 | 99.26c | $-225.96 | $-0.59 | needs ~882 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14949 | 3078 | 2954 | 31 | 98.92c | $-49.64 | $-0.02 | needs ~795 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9697 | 1086 | 1026 | 3 | 99.72c | $-32.86 | $-0.03 | needs ~1524 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14701 | 616 | 586 | 4 | 99.16c | $+77.00 | $+0.13 | needs ~383 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5837 | 5805 | 5713 | 426 | 92.75c | $-3150.84 | $-0.59 | needs ~786 more bets with no loss |

