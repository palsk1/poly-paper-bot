# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17942 coin-windows from 2026-11-10T10:30 to 2026-12-20T14:00 UTC (2260 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **253 of 17942** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12419 | 830 | 805 | 4 | 99.68c | $-23.21 | $-0.29 | needs ~3011 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9977 | 142 | 139 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2226 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12419 | 417 | 407 | 5 | 99.27c | $-21.15 | $-0.52 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15135 | 3118 | 3080 | 31 | 98.89c | $-1.27 | $-0.00 | needs ~823 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9798 | 1097 | 1072 | 3 | 99.71c | $-10.83 | $-0.10 | needs ~2643 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14879 | 624 | 612 | 4 | 99.15c | $+4.67 | $+0.08 | needs ~474 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5918 | 5886 | 5848 | 429 | 92.64c | $-240.62 | $-0.44 | needs ~703 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12419 | 830 | 778 | 4 | 99.69c | $-175.04 | $-0.22 | needs ~1978 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9977 | 142 | 134 | 0 | 99.81c | $+23.85 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12419 | 417 | 372 | 5 | 99.26c | $-223.53 | $-0.58 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15135 | 3118 | 2993 | 31 | 98.92c | $-23.84 | $-0.01 | needs ~772 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9798 | 1097 | 1037 | 3 | 99.72c | $-30.35 | $-0.03 | needs ~1516 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14879 | 624 | 594 | 4 | 99.17c | $+78.18 | $+0.13 | needs ~386 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5918 | 5886 | 5794 | 429 | 92.77c | $-3022.65 | $-0.56 | needs ~771 more bets with no loss |

