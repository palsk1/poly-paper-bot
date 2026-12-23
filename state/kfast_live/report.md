# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19661 coin-windows from 2026-11-10T10:30 to 2026-12-23T13:15 UTC (2451 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **276 of 19661** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13576 | 904 | 878 | 4 | 99.69c | $-22.20 | $-0.25 | needs ~3047 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10867 | 151 | 148 | 0 | 99.81c | $+1.36 | $+0.09 | needs ~2352 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13576 | 449 | 439 | 5 | 99.28c | $-19.28 | $-0.44 | needs ~887 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16583 | 3367 | 3327 | 34 | 98.90c | $-10.94 | $-0.03 | needs ~965 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10680 | 1192 | 1166 | 3 | 99.71c | $-9.11 | $-0.08 | needs ~2541 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16287 | 674 | 661 | 5 | 99.20c | $-4.89 | $-0.07 | needs ~689 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6459 | 6424 | 6384 | 478 | 92.65c | $-365.74 | $-0.61 | needs ~904 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13576 | 904 | 849 | 4 | 99.70c | $-159.52 | $-0.19 | needs ~1964 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10867 | 151 | 143 | 0 | 99.81c | $+24.75 | $+0.17 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13576 | 449 | 402 | 5 | 99.27c | $-205.20 | $-0.49 | needs ~866 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16583 | 3367 | 3231 | 34 | 98.93c | $-116.24 | $-0.04 | needs ~903 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10680 | 1192 | 1130 | 3 | 99.72c | $-6.09 | $-0.01 | needs ~1417 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16287 | 674 | 643 | 5 | 99.22c | $-13.32 | $-0.02 | needs ~571 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6459 | 6424 | 6326 | 478 | 92.78c | $-4282.19 | $-0.72 | needs ~973 more bets with no loss |

