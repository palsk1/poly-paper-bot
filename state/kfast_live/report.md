# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9995 coin-windows from 2026-11-10T10:30 to 2026-11-30T11:45 UTC (1377 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **169 of 9995** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7019 | 562 | 546 | 2 | 99.64c | $-6.28 | $-0.11 | needs ~1561 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5706 | 101 | 99 | 0 | 99.79c | $+1.04 | $+0.10 | needs ~2095 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7019 | 298 | 288 | 3 | 99.21c | $-8.06 | $-0.28 | needs ~591 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8499 | 1961 | 1941 | 24 | 98.85c | $-37.90 | $-0.20 | needs ~1077 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5632 | 742 | 725 | 3 | 99.70c | $-15.74 | $-0.22 | needs ~2660 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8365 | 418 | 410 | 3 | 99.02c | $+5.30 | $+0.13 | needs ~358 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3389 | 3368 | 3348 | 237 | 92.86c | $-125.73 | $-0.40 | needs ~472 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7019 | 562 | 531 | 2 | 99.65c | $-24.98 | $-0.05 | needs ~1076 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5706 | 101 | 96 | 0 | 99.80c | $+17.63 | $+0.18 | needs ~1166 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7019 | 298 | 262 | 3 | 99.21c | $-89.83 | $-0.33 | needs ~569 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8499 | 1961 | 1896 | 24 | 98.88c | $-381.75 | $-0.20 | needs ~1038 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5632 | 742 | 709 | 3 | 99.70c | $-104.76 | $-0.15 | needs ~1707 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8365 | 418 | 400 | 3 | 99.04c | $+75.23 | $+0.19 | needs ~305 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3389 | 3368 | 3320 | 237 | 93.00c | $-1582.74 | $-0.51 | needs ~514 more bets with no loss |

