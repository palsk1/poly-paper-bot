# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25787 coin-windows from 2026-11-10T10:30 to 2027-01-02T06:00 UTC (3132 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **376 of 25787** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17627 | 1185 | 1157 | 4 | 99.68c | $-15.87 | $-0.14 | needs ~2654 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14003 | 209 | 206 | 0 | 99.80c | $+2.09 | $+0.10 | needs ~2058 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17627 | 580 | 569 | 5 | 99.26c | $-9.38 | $-0.16 | needs ~728 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21638 | 4215 | 4171 | 40 | 98.90c | $+12.34 | $+0.03 | needs ~790 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13770 | 1598 | 1570 | 4 | 99.71c | $-10.88 | $-0.07 | needs ~2716 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21261 | 909 | 895 | 6 | 99.31c | $-8.39 | $-0.09 | needs ~921 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8463 | 8417 | 8373 | 613 | 92.77c | $-434.55 | $-0.56 | needs ~1069 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17627 | 1185 | 1124 | 4 | 99.69c | $-76.18 | $-0.07 | needs ~1628 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14003 | 209 | 198 | 0 | 99.80c | $+36.72 | $+0.18 | needs ~1051 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17627 | 580 | 522 | 5 | 99.26c | $-108.16 | $-0.20 | needs ~706 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21638 | 4215 | 4047 | 40 | 98.93c | $+134.35 | $+0.03 | needs ~690 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13770 | 1598 | 1530 | 4 | 99.71c | $+8.11 | $+0.01 | needs ~1439 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21261 | 909 | 876 | 6 | 99.32c | $-30.86 | $-0.03 | needs ~732 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8463 | 8417 | 8302 | 613 | 92.88c | $-5048.16 | $-0.65 | needs ~1146 more bets with no loss |

