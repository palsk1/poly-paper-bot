# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18167 coin-windows from 2026-11-10T10:30 to 2026-12-21T09:30 UTC (2285 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **256 of 18167** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12577 | 845 | 820 | 4 | 99.69c | $-23.06 | $-0.28 | needs ~3033 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10099 | 143 | 140 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2242 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12577 | 424 | 414 | 5 | 99.27c | $-20.80 | $-0.50 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15336 | 3159 | 3121 | 31 | 98.89c | $+1.91 | $+0.01 | needs ~794 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9927 | 1113 | 1088 | 3 | 99.71c | $-10.47 | $-0.10 | needs ~2613 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15072 | 632 | 620 | 4 | 99.16c | $+4.75 | $+0.08 | needs ~479 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5990 | 5957 | 5918 | 439 | 92.65c | $-297.02 | $-0.54 | needs ~789 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12577 | 845 | 793 | 4 | 99.69c | $-172.38 | $-0.21 | needs ~1983 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10099 | 143 | 135 | 0 | 99.81c | $+23.94 | $+0.18 | needs ~1168 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12577 | 424 | 379 | 5 | 99.27c | $-219.98 | $-0.56 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15336 | 3159 | 3033 | 31 | 98.92c | $+8.47 | $+0.00 | needs ~742 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9927 | 1113 | 1052 | 3 | 99.72c | $-25.79 | $-0.02 | needs ~1493 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15072 | 632 | 602 | 4 | 99.18c | $+79.63 | $+0.13 | needs ~388 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5990 | 5957 | 5864 | 439 | 92.78c | $-3589.19 | $-0.65 | needs ~859 more bets with no loss |

