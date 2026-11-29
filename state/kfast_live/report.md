# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9194 coin-windows from 2026-11-10T10:30 to 2026-11-29T04:30 UTC (1288 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **155 of 9194** windows. Reading the Kalshi book takes about 140 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6436 | 498 | 483 | 2 | 99.63c | $-7.57 | $-0.16 | needs ~1572 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5235 | 89 | 87 | 0 | 99.80c | $+0.88 | $+0.10 | needs ~2193 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6436 | 260 | 250 | 3 | 99.19c | $-10.39 | $-0.41 | needs ~605 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7806 | 1786 | 1769 | 24 | 98.82c | $-50.96 | $-0.29 | needs ~1173 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5168 | 656 | 639 | 3 | 99.71c | $-18.48 | $-0.29 | needs ~3057 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7686 | 376 | 368 | 2 | 99.06c | $+10.17 | $+0.28 | needs ~273 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3113 | 3095 | 3076 | 217 | 92.80c | $-89.48 | $-0.31 | needs ~402 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6436 | 498 | 469 | 2 | 99.64c | $-42.31 | $-0.09 | needs ~1109 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5235 | 89 | 84 | 0 | 99.80c | $+15.07 | $+0.18 | needs ~1210 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6436 | 260 | 225 | 3 | 99.18c | $-113.14 | $-0.48 | needs ~582 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7806 | 1786 | 1727 | 24 | 98.85c | $-514.59 | $-0.30 | needs ~1140 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5168 | 656 | 627 | 3 | 99.72c | $-137.36 | $-0.22 | needs ~1943 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7686 | 376 | 360 | 2 | 99.08c | $+121.61 | $+0.34 | needs ~228 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3113 | 3095 | 3051 | 217 | 92.93c | $-1185.06 | $-0.41 | needs ~439 more bets with no loss |

