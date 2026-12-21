# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18167 coin-windows from 2026-11-10T10:30 to 2026-12-21T06:30 UTC (2285 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **257 of 18167** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12571 | 848 | 823 | 4 | 99.69c | $-23.00 | $-0.28 | needs ~3030 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10095 | 143 | 140 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2242 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12571 | 425 | 415 | 5 | 99.27c | $-20.75 | $-0.50 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15331 | 3162 | 3124 | 31 | 98.89c | $+2.08 | $+0.01 | needs ~792 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9920 | 1113 | 1088 | 3 | 99.71c | $-10.48 | $-0.10 | needs ~2615 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15068 | 634 | 622 | 4 | 99.16c | $+4.80 | $+0.08 | needs ~479 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5999 | 5967 | 5928 | 439 | 92.65c | $-289.95 | $-0.52 | needs ~778 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12571 | 848 | 796 | 4 | 99.69c | $-171.56 | $-0.21 | needs ~1980 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10095 | 143 | 135 | 0 | 99.81c | $+23.94 | $+0.18 | needs ~1168 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12571 | 425 | 380 | 5 | 99.27c | $-219.43 | $-0.56 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15331 | 3162 | 3036 | 31 | 98.92c | $+10.20 | $+0.00 | needs ~741 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9920 | 1113 | 1052 | 3 | 99.72c | $-25.88 | $-0.02 | needs ~1494 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15068 | 634 | 604 | 4 | 99.18c | $+80.27 | $+0.13 | needs ~388 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5999 | 5967 | 5874 | 439 | 92.78c | $-3517.44 | $-0.64 | needs ~848 more bets with no loss |

