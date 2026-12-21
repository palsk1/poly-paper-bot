# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18122 coin-windows from 2026-11-10T10:30 to 2026-12-21T05:15 UTC (2280 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **256 of 18122** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12540 | 844 | 819 | 4 | 99.69c | $-23.06 | $-0.28 | needs ~3029 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10073 | 143 | 140 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2242 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12540 | 424 | 414 | 5 | 99.27c | $-20.80 | $-0.50 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15293 | 3154 | 3116 | 31 | 98.89c | $+1.76 | $+0.01 | needs ~794 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9898 | 1110 | 1085 | 3 | 99.71c | $-10.49 | $-0.10 | needs ~2609 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15031 | 632 | 620 | 4 | 99.16c | $+4.75 | $+0.08 | needs ~479 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5983 | 5951 | 5912 | 438 | 92.65c | $-292.36 | $-0.53 | needs ~782 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12540 | 844 | 792 | 4 | 99.69c | $-172.47 | $-0.21 | needs ~1982 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10073 | 143 | 135 | 0 | 99.81c | $+23.94 | $+0.18 | needs ~1168 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12540 | 424 | 379 | 5 | 99.27c | $-219.98 | $-0.56 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15293 | 3154 | 3028 | 31 | 98.92c | $+6.83 | $+0.00 | needs ~743 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9898 | 1110 | 1049 | 3 | 99.72c | $-26.24 | $-0.02 | needs ~1493 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15031 | 632 | 602 | 4 | 99.18c | $+79.63 | $+0.13 | needs ~388 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5983 | 5951 | 5858 | 438 | 92.78c | $-3542.08 | $-0.65 | needs ~852 more bets with no loss |

