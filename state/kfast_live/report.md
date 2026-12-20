# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17978 coin-windows from 2026-11-10T10:30 to 2026-12-20T18:00 UTC (2264 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **255 of 17978** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12433 | 836 | 811 | 5 | 99.68c | $-33.05 | $-0.41 | needs ~3611 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9985 | 142 | 139 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2226 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12433 | 421 | 411 | 6 | 99.27c | $-30.87 | $-0.75 | needs ~1078 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15169 | 3136 | 3098 | 32 | 98.89c | $-9.09 | $-0.03 | needs ~911 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9809 | 1102 | 1077 | 4 | 99.71c | $-20.69 | $-0.19 | needs ~3361 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14904 | 624 | 612 | 4 | 99.15c | $+4.68 | $+0.08 | needs ~474 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5939 | 5907 | 5868 | 434 | 92.64c | $-280.28 | $-0.51 | needs ~762 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12433 | 836 | 784 | 5 | 99.69c | $-273.02 | $-0.34 | needs ~2418 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9985 | 142 | 134 | 0 | 99.81c | $+23.85 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12433 | 421 | 376 | 6 | 99.26c | $-320.73 | $-0.83 | needs ~1053 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15169 | 3136 | 3011 | 32 | 98.92c | $-101.78 | $-0.03 | needs ~859 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9809 | 1102 | 1042 | 4 | 99.72c | $-128.60 | $-0.12 | needs ~2019 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14904 | 624 | 594 | 4 | 99.17c | $+78.27 | $+0.13 | needs ~386 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5939 | 5907 | 5814 | 434 | 92.78c | $-3418.57 | $-0.63 | needs ~831 more bets with no loss |

