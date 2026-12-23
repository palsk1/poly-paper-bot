# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19432 coin-windows from 2026-11-10T10:30 to 2026-12-23T03:30 UTC (2426 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **274 of 19432** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 222 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13437 | 894 | 868 | 4 | 99.69c | $-22.25 | $-0.26 | needs ~3023 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10770 | 149 | 146 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2320 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13437 | 446 | 436 | 5 | 99.27c | $-19.43 | $-0.44 | needs ~888 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16392 | 3326 | 3286 | 34 | 98.90c | $-14.35 | $-0.04 | needs ~997 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10586 | 1179 | 1154 | 3 | 99.71c | $-9.14 | $-0.08 | needs ~2520 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16105 | 670 | 657 | 5 | 99.20c | $-4.96 | $-0.08 | needs ~687 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6373 | 6338 | 6298 | 473 | 92.64c | $-366.73 | $-0.63 | needs ~901 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13437 | 894 | 839 | 4 | 99.70c | $-160.87 | $-0.19 | needs ~1957 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10770 | 149 | 141 | 0 | 99.81c | $+24.57 | $+0.17 | needs ~1184 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13437 | 446 | 399 | 5 | 99.27c | $-206.70 | $-0.50 | needs ~866 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16392 | 3326 | 3192 | 34 | 98.93c | $-151.49 | $-0.05 | needs ~937 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10586 | 1179 | 1117 | 3 | 99.72c | $-7.46 | $-0.01 | needs ~1413 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16105 | 670 | 639 | 5 | 99.21c | $-14.32 | $-0.02 | needs ~570 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6373 | 6338 | 6240 | 473 | 92.76c | $-4294.93 | $-0.74 | needs ~971 more bets with no loss |

