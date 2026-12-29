# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23540 coin-windows from 2026-11-10T10:30 to 2026-12-29T20:15 UTC (2882 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **345 of 23540** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16083 | 1116 | 1088 | 4 | 99.69c | $-17.64 | $-0.16 | needs ~2779 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12802 | 199 | 196 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2691 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16083 | 531 | 520 | 5 | 99.26c | $-12.77 | $-0.25 | needs ~774 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19738 | 3959 | 3916 | 38 | 98.91c | $+4.33 | $+0.01 | needs ~857 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12599 | 1503 | 1475 | 4 | 99.70c | $-11.57 | $-0.08 | needs ~2647 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19381 | 847 | 834 | 5 | 99.30c | $-1.39 | $-0.02 | needs ~748 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7843 | 7799 | 7755 | 570 | 92.76c | $-419.80 | $-0.58 | needs ~1031 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16083 | 1116 | 1056 | 4 | 99.69c | $-98.63 | $-0.09 | needs ~1726 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12802 | 199 | 188 | 0 | 99.82c | $+30.60 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16083 | 531 | 475 | 5 | 99.25c | $-141.96 | $-0.29 | needs ~752 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19738 | 3959 | 3804 | 38 | 98.94c | $+48.43 | $+0.01 | needs ~771 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12599 | 1503 | 1438 | 4 | 99.71c | $-6.42 | $-0.00 | needs ~1455 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19381 | 847 | 816 | 5 | 99.32c | $+34.73 | $+0.04 | needs ~586 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7843 | 7799 | 7688 | 570 | 92.88c | $-4866.40 | $-0.68 | needs ~1104 more bets with no loss |

