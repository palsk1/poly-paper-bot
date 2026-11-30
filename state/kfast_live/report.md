# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10130 coin-windows from 2026-11-10T10:30 to 2026-11-30T15:30 UTC (1392 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **169 of 10130** windows. Reading the Kalshi book takes about 140 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7117 | 564 | 547 | 2 | 99.64c | $-6.29 | $-0.11 | needs ~1565 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5789 | 101 | 99 | 0 | 99.79c | $+1.04 | $+0.10 | needs ~2095 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7117 | 298 | 288 | 3 | 99.21c | $-8.06 | $-0.28 | needs ~591 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8620 | 1980 | 1960 | 24 | 98.84c | $-35.06 | $-0.18 | needs ~1045 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5704 | 746 | 729 | 3 | 99.70c | $-15.71 | $-0.22 | needs ~2667 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8482 | 421 | 413 | 3 | 99.02c | $+5.30 | $+0.13 | needs ~361 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3425 | 3404 | 3383 | 240 | 92.89c | $-139.07 | $-0.44 | needs ~495 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7117 | 564 | 532 | 2 | 99.65c | $-24.90 | $-0.05 | needs ~1076 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5789 | 101 | 96 | 0 | 99.80c | $+17.63 | $+0.18 | needs ~1166 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7117 | 298 | 262 | 3 | 99.21c | $-89.83 | $-0.33 | needs ~569 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8620 | 1980 | 1914 | 24 | 98.88c | $-356.49 | $-0.19 | needs ~1010 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5704 | 746 | 713 | 3 | 99.70c | $-104.13 | $-0.14 | needs ~1709 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8482 | 421 | 402 | 3 | 99.04c | $+75.43 | $+0.19 | needs ~306 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3425 | 3404 | 3355 | 240 | 93.02c | $-1719.32 | $-0.55 | needs ~538 more bets with no loss |

