# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17942 coin-windows from 2026-11-10T10:30 to 2026-12-20T17:00 UTC (2260 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **253 of 17942** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12412 | 834 | 809 | 4 | 99.68c | $-23.18 | $-0.29 | needs ~3019 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9968 | 142 | 139 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2226 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12412 | 418 | 408 | 5 | 99.27c | $-21.10 | $-0.52 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15140 | 3129 | 3091 | 31 | 98.89c | $+0.44 | $+0.00 | needs ~804 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9793 | 1098 | 1073 | 3 | 99.71c | $-10.73 | $-0.10 | needs ~2626 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14879 | 624 | 612 | 4 | 99.15c | $+4.68 | $+0.08 | needs ~474 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5926 | 5894 | 5855 | 431 | 92.65c | $-264.00 | $-0.48 | needs ~738 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12412 | 834 | 782 | 4 | 99.69c | $-174.41 | $-0.22 | needs ~1980 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9968 | 142 | 134 | 0 | 99.81c | $+23.85 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12412 | 418 | 373 | 5 | 99.26c | $-223.03 | $-0.58 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15140 | 3129 | 3004 | 31 | 98.92c | $-6.47 | $-0.00 | needs ~753 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9793 | 1098 | 1038 | 3 | 99.72c | $-29.33 | $-0.03 | needs ~1507 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14879 | 624 | 594 | 4 | 99.17c | $+78.27 | $+0.13 | needs ~386 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5926 | 5894 | 5801 | 431 | 92.79c | $-3253.99 | $-0.60 | needs ~807 more bets with no loss |

