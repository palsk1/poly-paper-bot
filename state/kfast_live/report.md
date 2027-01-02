# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25742 coin-windows from 2026-11-10T10:30 to 2027-01-02T03:00 UTC (3127 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **376 of 25742** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17598 | 1183 | 1155 | 4 | 99.68c | $-15.87 | $-0.14 | needs ~2649 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13981 | 209 | 206 | 0 | 99.80c | $+2.09 | $+0.10 | needs ~2058 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17598 | 577 | 566 | 5 | 99.26c | $-9.53 | $-0.17 | needs ~729 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21600 | 4207 | 4163 | 40 | 98.90c | $+12.18 | $+0.03 | needs ~791 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13748 | 1597 | 1569 | 4 | 99.71c | $-10.88 | $-0.07 | needs ~2714 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21222 | 909 | 895 | 6 | 99.31c | $-8.39 | $-0.09 | needs ~921 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8448 | 8402 | 8358 | 612 | 92.78c | $-442.45 | $-0.57 | needs ~1082 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17598 | 1183 | 1122 | 4 | 99.69c | $-76.36 | $-0.07 | needs ~1627 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13981 | 209 | 198 | 0 | 99.80c | $+36.72 | $+0.18 | needs ~1051 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17598 | 577 | 519 | 5 | 99.26c | $-109.66 | $-0.20 | needs ~707 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21600 | 4207 | 4039 | 40 | 98.92c | $+132.60 | $+0.03 | needs ~690 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13748 | 1597 | 1529 | 4 | 99.71c | $+8.02 | $+0.01 | needs ~1438 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21222 | 909 | 876 | 6 | 99.32c | $-30.86 | $-0.03 | needs ~732 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8448 | 8402 | 8287 | 612 | 92.89c | $-5125.28 | $-0.66 | needs ~1159 more bets with no loss |

