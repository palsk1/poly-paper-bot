# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10040 coin-windows from 2026-11-10T10:30 to 2026-11-30T13:00 UTC (1382 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **169 of 10040** windows. Reading the Kalshi book takes about 140 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7050 | 564 | 547 | 2 | 99.64c | $-6.29 | $-0.11 | needs ~1565 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5731 | 101 | 99 | 0 | 99.79c | $+1.04 | $+0.10 | needs ~2095 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7050 | 298 | 288 | 3 | 99.21c | $-8.06 | $-0.28 | needs ~591 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8537 | 1967 | 1947 | 24 | 98.85c | $-37.69 | $-0.20 | needs ~1077 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5658 | 744 | 727 | 3 | 99.70c | $-15.74 | $-0.22 | needs ~2667 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8401 | 418 | 410 | 3 | 99.02c | $+5.30 | $+0.13 | needs ~358 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3403 | 3382 | 3361 | 240 | 92.87c | $-148.81 | $-0.47 | needs ~508 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7050 | 564 | 532 | 2 | 99.65c | $-24.90 | $-0.05 | needs ~1076 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5731 | 101 | 96 | 0 | 99.80c | $+17.63 | $+0.18 | needs ~1166 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7050 | 298 | 262 | 3 | 99.21c | $-89.83 | $-0.33 | needs ~569 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8537 | 1967 | 1901 | 24 | 98.88c | $-379.64 | $-0.20 | needs ~1037 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5658 | 744 | 711 | 3 | 99.70c | $-104.58 | $-0.15 | needs ~1710 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8401 | 418 | 400 | 3 | 99.04c | $+75.23 | $+0.19 | needs ~305 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3403 | 3382 | 3333 | 240 | 93.01c | $-1813.30 | $-0.58 | needs ~550 more bets with no loss |

