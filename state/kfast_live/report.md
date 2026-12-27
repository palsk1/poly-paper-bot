# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22073 coin-windows from 2026-11-10T10:30 to 2026-12-27T08:15 UTC (2719 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **322 of 22073** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15139 | 1053 | 1025 | 4 | 99.68c | $-18.54 | $-0.18 | needs ~2771 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12075 | 186 | 183 | 0 | 99.81c | $+1.52 | $+0.08 | needs ~2583 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15139 | 506 | 495 | 5 | 99.25c | $-14.19 | $-0.29 | needs ~786 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18547 | 3759 | 3716 | 36 | 98.90c | $+6.85 | $+0.02 | needs ~806 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11887 | 1417 | 1389 | 4 | 99.69c | $-12.49 | $-0.09 | needs ~2622 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18212 | 795 | 782 | 5 | 99.27c | $-1.92 | $-0.02 | needs ~717 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7348 | 7309 | 7267 | 528 | 92.75c | $-323.68 | $-0.48 | needs ~873 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15139 | 1053 | 995 | 4 | 99.69c | $-112.14 | $-0.11 | needs ~1750 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12075 | 186 | 177 | 0 | 99.82c | $+29.18 | $+0.16 | needs ~1227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15139 | 506 | 453 | 5 | 99.25c | $-155.77 | $-0.33 | needs ~765 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18547 | 3759 | 3610 | 36 | 98.93c | $+70.53 | $+0.02 | needs ~728 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11887 | 1417 | 1352 | 4 | 99.70c | $-22.23 | $-0.02 | needs ~1483 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18212 | 795 | 764 | 5 | 99.28c | $+25.54 | $+0.03 | needs ~571 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7348 | 7309 | 7205 | 528 | 92.87c | $-3888.98 | $-0.58 | needs ~946 more bets with no loss |

