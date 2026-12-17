# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16367 coin-windows from 2026-11-10T10:30 to 2026-12-17T03:30 UTC (2085 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **233 of 16367** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11409 | 769 | 745 | 4 | 99.68c | $-23.93 | $-0.32 | needs ~2945 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9206 | 135 | 132 | 0 | 99.80c | $+1.33 | $+0.10 | needs ~2149 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11409 | 389 | 379 | 5 | 99.25c | $-22.63 | $-0.59 | needs ~908 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13843 | 2893 | 2859 | 29 | 98.87c | $+1.97 | $+0.01 | needs ~756 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9051 | 1024 | 1000 | 3 | 99.72c | $-12.39 | $-0.12 | needs ~2775 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13614 | 583 | 572 | 4 | 99.10c | $+4.32 | $+0.08 | needs ~452 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5399 | 5371 | 5335 | 391 | 92.68c | $-238.26 | $-0.48 | needs ~689 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11409 | 769 | 723 | 4 | 99.68c | $-186.58 | $-0.26 | needs ~1977 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9206 | 135 | 128 | 0 | 99.80c | $+23.12 | $+0.18 | needs ~1151 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11409 | 389 | 344 | 5 | 99.25c | $-238.57 | $-0.67 | needs ~884 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13843 | 2893 | 2780 | 29 | 98.90c | $+4.98 | $+0.00 | needs ~714 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9051 | 1024 | 973 | 3 | 99.72c | $-50.45 | $-0.05 | needs ~1615 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13614 | 583 | 555 | 4 | 99.12c | $+71.62 | $+0.13 | needs ~374 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5399 | 5371 | 5289 | 391 | 92.82c | $-2965.10 | $-0.60 | needs ~757 more bets with no loss |

