# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17987 coin-windows from 2026-11-10T10:30 to 2026-12-20T22:30 UTC (2265 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **254 of 17987** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12448 | 839 | 814 | 4 | 99.69c | $-23.09 | $-0.28 | needs ~3017 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9996 | 142 | 139 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2226 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12448 | 423 | 413 | 5 | 99.27c | $-20.85 | $-0.50 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15180 | 3138 | 3100 | 31 | 98.89c | $+0.74 | $+0.00 | needs ~803 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9823 | 1103 | 1078 | 3 | 99.71c | $-10.56 | $-0.10 | needs ~2606 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14919 | 627 | 615 | 4 | 99.15c | $+4.68 | $+0.08 | needs ~476 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5940 | 5908 | 5869 | 434 | 92.65c | $-282.57 | $-0.52 | needs ~766 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12448 | 839 | 787 | 4 | 99.69c | $-173.19 | $-0.22 | needs ~1978 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9996 | 142 | 134 | 0 | 99.81c | $+23.85 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12448 | 423 | 378 | 5 | 99.27c | $-220.48 | $-0.56 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15180 | 3138 | 3012 | 31 | 98.92c | $-3.13 | $-0.00 | needs ~751 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9823 | 1103 | 1043 | 3 | 99.72c | $-27.35 | $-0.03 | needs ~1496 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14919 | 627 | 597 | 4 | 99.17c | $+78.54 | $+0.13 | needs ~387 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5940 | 5908 | 5815 | 434 | 92.78c | $-3442.15 | $-0.63 | needs ~835 more bets with no loss |

