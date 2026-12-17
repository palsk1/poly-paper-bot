# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16394 coin-windows from 2026-11-10T10:30 to 2026-12-17T04:15 UTC (2088 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **234 of 16394** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11424 | 769 | 745 | 4 | 99.68c | $-23.93 | $-0.32 | needs ~2945 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9220 | 135 | 132 | 0 | 99.80c | $+1.33 | $+0.10 | needs ~2149 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11424 | 389 | 379 | 5 | 99.25c | $-22.63 | $-0.59 | needs ~908 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13865 | 2900 | 2866 | 30 | 98.87c | $-6.27 | $-0.02 | needs ~845 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9066 | 1024 | 1000 | 3 | 99.72c | $-12.39 | $-0.12 | needs ~2775 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13634 | 584 | 573 | 4 | 99.11c | $+4.33 | $+0.08 | needs ~452 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5411 | 5383 | 5347 | 392 | 92.68c | $-238.25 | $-0.48 | needs ~689 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11424 | 769 | 723 | 4 | 99.68c | $-186.58 | $-0.26 | needs ~1977 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9220 | 135 | 128 | 0 | 99.80c | $+23.12 | $+0.18 | needs ~1151 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11424 | 389 | 344 | 5 | 99.25c | $-238.57 | $-0.67 | needs ~884 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13865 | 2900 | 2787 | 30 | 98.90c | $-77.66 | $-0.03 | needs ~802 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9066 | 1024 | 973 | 3 | 99.72c | $-50.45 | $-0.05 | needs ~1615 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13634 | 584 | 556 | 4 | 99.12c | $+71.80 | $+0.13 | needs ~374 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5411 | 5383 | 5301 | 392 | 92.82c | $-2965.25 | $-0.60 | needs ~757 more bets with no loss |

