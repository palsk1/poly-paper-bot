# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16025 coin-windows from 2026-11-10T10:30 to 2026-12-16T16:00 UTC (2047 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **228 of 16025** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11174 | 758 | 734 | 3 | 99.68c | $-14.12 | $-0.19 | needs ~2337 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9026 | 134 | 131 | 0 | 99.80c | $+1.33 | $+0.10 | needs ~2132 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11174 | 383 | 373 | 4 | 99.25c | $-13.05 | $-0.35 | needs ~734 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13558 | 2844 | 2812 | 26 | 98.88c | $+23.54 | $+0.08 | needs ~518 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8882 | 1009 | 985 | 3 | 99.72c | $-12.48 | $-0.13 | needs ~2753 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13337 | 576 | 565 | 3 | 99.15c | $+11.55 | $+0.21 | needs ~335 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5291 | 5263 | 5228 | 377 | 92.71c | $-188.46 | $-0.39 | needs ~613 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11174 | 758 | 714 | 3 | 99.68c | $-89.12 | $-0.12 | needs ~1535 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9026 | 134 | 128 | 0 | 99.80c | $+23.12 | $+0.18 | needs ~1151 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11174 | 383 | 340 | 4 | 99.25c | $-142.15 | $-0.40 | needs ~714 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13558 | 2844 | 2734 | 26 | 98.92c | $+220.56 | $+0.08 | needs ~480 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8882 | 1009 | 958 | 3 | 99.72c | $-52.44 | $-0.05 | needs ~1611 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13337 | 576 | 548 | 3 | 99.16c | $+146.08 | $+0.26 | needs ~259 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5291 | 5263 | 5184 | 377 | 92.85c | $-2449.77 | $-0.50 | needs ~681 more bets with no loss |

