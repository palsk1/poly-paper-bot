# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15744 coin-windows from 2026-11-10T10:30 to 2026-12-15T12:45 UTC (2016 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **223 of 15744** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10994 | 747 | 723 | 3 | 99.67c | $-14.16 | $-0.20 | needs ~2309 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8882 | 131 | 128 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2083 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10994 | 381 | 371 | 4 | 99.25c | $-13.15 | $-0.35 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13334 | 2807 | 2775 | 26 | 98.88c | $+20.95 | $+0.08 | needs ~541 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8737 | 1000 | 977 | 3 | 99.71c | $-12.50 | $-0.13 | needs ~2735 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13116 | 570 | 560 | 3 | 99.14c | $+11.54 | $+0.21 | needs ~332 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5188 | 5161 | 5126 | 371 | 92.71c | $-198.03 | $-0.41 | needs ~624 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10994 | 747 | 703 | 3 | 99.68c | $-90.48 | $-0.13 | needs ~1526 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8882 | 131 | 125 | 0 | 99.80c | $+22.85 | $+0.18 | needs ~1139 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10994 | 381 | 339 | 4 | 99.25c | $-142.84 | $-0.41 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13334 | 2807 | 2697 | 26 | 98.91c | $+194.28 | $+0.07 | needs ~503 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8737 | 1000 | 950 | 3 | 99.72c | $-53.42 | $-0.06 | needs ~1609 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13116 | 570 | 543 | 3 | 99.15c | $+145.53 | $+0.27 | needs ~258 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5188 | 5161 | 5083 | 371 | 92.85c | $-2535.90 | $-0.53 | needs ~691 more bets with no loss |

