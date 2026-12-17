# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16367 coin-windows from 2026-11-10T10:30 to 2026-12-17T05:30 UTC (2085 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **235 of 16367** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11410 | 768 | 744 | 4 | 99.68c | $-23.93 | $-0.32 | needs ~2941 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9207 | 135 | 132 | 0 | 99.80c | $+1.33 | $+0.10 | needs ~2149 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11410 | 388 | 378 | 5 | 99.25c | $-22.68 | $-0.60 | needs ~908 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13845 | 2891 | 2857 | 29 | 98.87c | $+2.15 | $+0.01 | needs ~753 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9052 | 1025 | 1001 | 3 | 99.72c | $-12.38 | $-0.12 | needs ~2776 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13614 | 582 | 571 | 4 | 99.11c | $+3.88 | $+0.07 | needs ~461 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5395 | 5367 | 5331 | 389 | 92.68c | $-221.01 | $-0.44 | needs ~663 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11410 | 768 | 722 | 4 | 99.68c | $-186.67 | $-0.26 | needs ~1975 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9207 | 135 | 128 | 0 | 99.80c | $+23.12 | $+0.18 | needs ~1151 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11410 | 388 | 343 | 5 | 99.25c | $-239.07 | $-0.67 | needs ~884 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13845 | 2891 | 2778 | 29 | 98.90c | $+6.69 | $+0.00 | needs ~711 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9052 | 1025 | 974 | 3 | 99.72c | $-50.27 | $-0.05 | needs ~1615 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13614 | 582 | 554 | 4 | 99.13c | $+67.41 | $+0.12 | needs ~382 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5395 | 5367 | 5285 | 389 | 92.82c | $-2790.21 | $-0.56 | needs ~731 more bets with no loss |

