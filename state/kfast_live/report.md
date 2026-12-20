# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17852 coin-windows from 2026-11-10T10:30 to 2026-12-20T07:15 UTC (2250 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **255 of 17852** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12363 | 821 | 796 | 4 | 99.68c | $-23.31 | $-0.29 | needs ~3000 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9945 | 142 | 139 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2226 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12363 | 416 | 406 | 5 | 99.27c | $-21.20 | $-0.52 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15059 | 3099 | 3061 | 31 | 98.89c | $-2.67 | $-0.01 | needs ~836 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9766 | 1092 | 1067 | 3 | 99.72c | $-10.97 | $-0.10 | needs ~2658 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14807 | 622 | 610 | 4 | 99.15c | $+4.66 | $+0.08 | needs ~473 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5883 | 5851 | 5813 | 427 | 92.62c | $-234.56 | $-0.43 | needs ~691 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12363 | 821 | 769 | 4 | 99.69c | $-176.76 | $-0.23 | needs ~1977 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9945 | 142 | 134 | 0 | 99.81c | $+23.85 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12363 | 416 | 371 | 5 | 99.26c | $-224.03 | $-0.58 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15059 | 3099 | 2974 | 31 | 98.92c | $-38.78 | $-0.01 | needs ~786 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9766 | 1092 | 1032 | 3 | 99.72c | $-31.96 | $-0.03 | needs ~1524 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14807 | 622 | 592 | 4 | 99.17c | $+77.91 | $+0.13 | needs ~385 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5883 | 5851 | 5759 | 427 | 92.75c | $-2963.04 | $-0.55 | needs ~760 more bets with no loss |

