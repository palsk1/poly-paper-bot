# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17762 coin-windows from 2026-11-10T10:30 to 2026-12-19T22:45 UTC (2240 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **252 of 17762** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12310 | 820 | 794 | 4 | 99.68c | $-23.34 | $-0.29 | needs ~2998 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9897 | 142 | 138 | 0 | 99.80c | $+1.33 | $+0.10 | needs ~2244 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12310 | 415 | 405 | 5 | 99.27c | $-21.25 | $-0.52 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14989 | 3087 | 3050 | 31 | 98.89c | $-3.34 | $-0.01 | needs ~842 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9722 | 1088 | 1063 | 3 | 99.71c | $-11.01 | $-0.10 | needs ~2656 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14740 | 618 | 606 | 4 | 99.14c | $+4.65 | $+0.08 | needs ~470 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5851 | 5819 | 5781 | 426 | 92.63c | $-250.02 | $-0.46 | needs ~714 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12310 | 820 | 767 | 4 | 99.69c | $-177.18 | $-0.23 | needs ~1976 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9897 | 142 | 133 | 0 | 99.81c | $+23.66 | $+0.18 | needs ~1165 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12310 | 415 | 370 | 5 | 99.26c | $-224.57 | $-0.59 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14989 | 3087 | 2963 | 31 | 98.92c | $-45.90 | $-0.02 | needs ~793 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9722 | 1088 | 1028 | 3 | 99.72c | $-32.68 | $-0.03 | needs ~1525 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14740 | 618 | 588 | 4 | 99.16c | $+77.46 | $+0.13 | needs ~383 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5851 | 5819 | 5727 | 426 | 92.76c | $-3115.79 | $-0.58 | needs ~782 more bets with no loss |

