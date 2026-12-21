# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18212 coin-windows from 2026-11-10T10:30 to 2026-12-21T10:45 UTC (2290 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **258 of 18212** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12604 | 848 | 822 | 4 | 99.69c | $-23.07 | $-0.28 | needs ~3042 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10113 | 143 | 140 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2242 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12604 | 426 | 416 | 5 | 99.27c | $-20.70 | $-0.50 | needs ~902 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15369 | 3165 | 3127 | 31 | 98.89c | $+3.12 | $+0.01 | needs ~780 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9942 | 1116 | 1091 | 3 | 99.71c | $-10.06 | $-0.09 | needs ~2543 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15103 | 634 | 622 | 4 | 99.16c | $+4.80 | $+0.08 | needs ~479 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6009 | 5976 | 5936 | 441 | 92.65c | $-305.48 | $-0.55 | needs ~801 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12604 | 848 | 794 | 4 | 99.69c | $-172.25 | $-0.21 | needs ~1984 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10113 | 143 | 135 | 0 | 99.81c | $+23.94 | $+0.18 | needs ~1168 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12604 | 426 | 381 | 5 | 99.27c | $-218.98 | $-0.56 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15369 | 3165 | 3039 | 31 | 98.92c | $+20.25 | $+0.01 | needs ~729 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9942 | 1116 | 1055 | 3 | 99.72c | $-21.51 | $-0.02 | needs ~1457 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15103 | 634 | 604 | 4 | 99.18c | $+80.27 | $+0.13 | needs ~388 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6009 | 5976 | 5881 | 441 | 92.78c | $-3673.35 | $-0.67 | needs ~871 more bets with no loss |

