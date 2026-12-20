# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17987 coin-windows from 2026-11-10T10:30 to 2026-12-20T15:15 UTC (2265 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **253 of 17987** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12450 | 831 | 806 | 4 | 99.68c | $-23.21 | $-0.29 | needs ~3015 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10003 | 142 | 139 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2226 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12450 | 418 | 408 | 5 | 99.27c | $-21.10 | $-0.52 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15174 | 3127 | 3089 | 31 | 98.89c | $-0.70 | $-0.00 | needs ~818 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9826 | 1100 | 1075 | 3 | 99.72c | $-10.82 | $-0.10 | needs ~2648 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14916 | 624 | 612 | 4 | 99.15c | $+4.67 | $+0.08 | needs ~474 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5933 | 5901 | 5863 | 429 | 92.64c | $-228.72 | $-0.42 | needs ~685 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12450 | 831 | 779 | 4 | 99.69c | $-174.95 | $-0.22 | needs ~1980 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10003 | 142 | 134 | 0 | 99.81c | $+23.85 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12450 | 418 | 373 | 5 | 99.26c | $-223.03 | $-0.58 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15174 | 3127 | 3002 | 31 | 98.92c | $-18.08 | $-0.01 | needs ~767 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9826 | 1100 | 1040 | 3 | 99.72c | $-29.99 | $-0.03 | needs ~1517 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14916 | 624 | 594 | 4 | 99.17c | $+78.18 | $+0.13 | needs ~386 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5933 | 5901 | 5809 | 429 | 92.77c | $-2903.49 | $-0.53 | needs ~754 more bets with no loss |

