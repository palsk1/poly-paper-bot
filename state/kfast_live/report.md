# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23630 coin-windows from 2026-11-10T10:30 to 2026-12-29T22:45 UTC (2892 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **347 of 23630** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16141 | 1122 | 1094 | 4 | 99.69c | $-17.50 | $-0.16 | needs ~2770 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12844 | 199 | 196 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2691 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16141 | 534 | 523 | 5 | 99.26c | $-12.56 | $-0.24 | needs ~771 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19808 | 3971 | 3928 | 38 | 98.91c | $+6.29 | $+0.02 | needs ~836 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12640 | 1507 | 1479 | 4 | 99.70c | $-11.57 | $-0.08 | needs ~2655 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19451 | 850 | 837 | 5 | 99.30c | $-1.36 | $-0.02 | needs ~750 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7876 | 7832 | 7788 | 573 | 92.76c | $-429.97 | $-0.59 | needs ~1047 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16141 | 1122 | 1062 | 4 | 99.69c | $-96.80 | $-0.09 | needs ~1718 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12844 | 199 | 188 | 0 | 99.82c | $+30.60 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16141 | 534 | 478 | 5 | 99.25c | $-139.85 | $-0.28 | needs ~749 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19808 | 3971 | 3816 | 38 | 98.93c | $+68.57 | $+0.02 | needs ~749 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12640 | 1507 | 1442 | 4 | 99.71c | $-6.06 | $-0.00 | needs ~1456 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19451 | 850 | 819 | 5 | 99.32c | $+35.23 | $+0.04 | needs ~587 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7876 | 7832 | 7721 | 573 | 92.88c | $-4969.01 | $-0.69 | needs ~1121 more bets with no loss |

