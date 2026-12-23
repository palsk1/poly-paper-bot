# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19319 coin-windows from 2026-11-10T10:30 to 2026-12-23T01:00 UTC (2413 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **273 of 19319** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 222 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13342 | 891 | 865 | 4 | 99.69c | $-22.28 | $-0.26 | needs ~3019 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10692 | 149 | 146 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2320 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13342 | 445 | 435 | 5 | 99.27c | $-19.48 | $-0.45 | needs ~888 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16292 | 3317 | 3278 | 34 | 98.90c | $-14.51 | $-0.04 | needs ~998 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10510 | 1171 | 1146 | 3 | 99.71c | $-9.20 | $-0.08 | needs ~2513 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16003 | 668 | 655 | 5 | 99.19c | $-4.96 | $-0.08 | needs ~685 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6355 | 6320 | 6280 | 470 | 92.65c | $-357.50 | $-0.61 | needs ~889 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13342 | 891 | 836 | 4 | 99.69c | $-161.41 | $-0.19 | needs ~1956 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10692 | 149 | 141 | 0 | 99.81c | $+24.57 | $+0.17 | needs ~1184 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13342 | 445 | 398 | 5 | 99.27c | $-207.20 | $-0.50 | needs ~866 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16292 | 3317 | 3184 | 34 | 98.93c | $-153.38 | $-0.05 | needs ~938 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10510 | 1171 | 1110 | 3 | 99.72c | $-8.63 | $-0.01 | needs ~1414 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16003 | 668 | 637 | 5 | 99.21c | $-14.50 | $-0.02 | needs ~568 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6355 | 6320 | 6222 | 470 | 92.78c | $-4200.80 | $-0.72 | needs ~958 more bets with no loss |

