# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17762 coin-windows from 2026-11-10T10:30 to 2026-12-20T00:30 UTC (2240 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **252 of 17762** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12304 | 818 | 793 | 4 | 99.68c | $-23.32 | $-0.29 | needs ~2991 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9894 | 141 | 138 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12304 | 414 | 404 | 5 | 99.26c | $-21.30 | $-0.53 | needs ~904 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14982 | 3086 | 3048 | 31 | 98.88c | $-3.18 | $-0.01 | needs ~838 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9716 | 1088 | 1063 | 3 | 99.71c | $-10.99 | $-0.10 | needs ~2652 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14732 | 618 | 606 | 4 | 99.14c | $+4.66 | $+0.08 | needs ~470 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5857 | 5825 | 5787 | 426 | 92.63c | $-246.78 | $-0.46 | needs ~709 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12304 | 818 | 766 | 4 | 99.69c | $-177.12 | $-0.23 | needs ~1973 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9894 | 141 | 133 | 0 | 99.81c | $+23.67 | $+0.18 | needs ~1165 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12304 | 414 | 369 | 5 | 99.26c | $-225.03 | $-0.59 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14982 | 3086 | 2961 | 31 | 98.92c | $-44.03 | $-0.01 | needs ~789 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9716 | 1088 | 1028 | 3 | 99.72c | $-32.50 | $-0.03 | needs ~1523 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14732 | 618 | 588 | 4 | 99.16c | $+77.55 | $+0.13 | needs ~383 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5857 | 5825 | 5733 | 426 | 92.76c | $-3082.43 | $-0.57 | needs ~778 more bets with no loss |

