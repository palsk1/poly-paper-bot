# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17555 coin-windows from 2026-11-10T10:30 to 2026-12-19T12:15 UTC (2217 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **252 of 17555** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12171 | 800 | 776 | 4 | 99.68c | $-23.54 | $-0.30 | needs ~2976 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9793 | 141 | 138 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12171 | 408 | 398 | 5 | 99.26c | $-21.64 | $-0.54 | needs ~906 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14814 | 3054 | 3020 | 31 | 98.88c | $-4.98 | $-0.02 | needs ~856 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9621 | 1078 | 1053 | 3 | 99.71c | $-11.14 | $-0.11 | needs ~2656 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14566 | 609 | 597 | 4 | 99.13c | $+4.61 | $+0.08 | needs ~464 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5783 | 5751 | 5714 | 424 | 92.57c | $-247.47 | $-0.47 | needs ~705 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12171 | 800 | 749 | 4 | 99.69c | $-180.67 | $-0.24 | needs ~1975 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9793 | 141 | 133 | 0 | 99.81c | $+23.67 | $+0.18 | needs ~1165 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12171 | 408 | 363 | 5 | 99.26c | $-228.56 | $-0.61 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14814 | 3054 | 2932 | 31 | 98.91c | $-61.88 | $-0.02 | needs ~807 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9621 | 1078 | 1018 | 3 | 99.72c | $-34.75 | $-0.03 | needs ~1530 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14566 | 609 | 579 | 4 | 99.15c | $+76.28 | $+0.13 | needs ~380 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5783 | 5751 | 5660 | 424 | 92.71c | $-3092.46 | $-0.58 | needs ~773 more bets with no loss |

