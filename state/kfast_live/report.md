# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19976 coin-windows from 2026-11-10T10:30 to 2026-12-23T23:15 UTC (2486 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **280 of 19976** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13773 | 912 | 886 | 4 | 99.69c | $-22.16 | $-0.25 | needs ~3066 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11028 | 152 | 149 | 0 | 99.81c | $+1.36 | $+0.09 | needs ~2368 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13773 | 451 | 441 | 5 | 99.28c | $-19.18 | $-0.43 | needs ~887 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16831 | 3413 | 3373 | 35 | 98.90c | $-15.22 | $-0.05 | needs ~1015 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10842 | 1209 | 1183 | 3 | 99.72c | $-9.04 | $-0.08 | needs ~2566 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16531 | 686 | 673 | 6 | 99.14c | $-10.09 | $-0.15 | needs ~738 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6575 | 6539 | 6499 | 491 | 92.61c | $-388.95 | $-0.64 | needs ~937 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13773 | 912 | 857 | 4 | 99.70c | $-158.52 | $-0.18 | needs ~1970 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11028 | 152 | 144 | 0 | 99.81c | $+24.84 | $+0.17 | needs ~1195 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13773 | 451 | 404 | 5 | 99.27c | $-204.20 | $-0.49 | needs ~865 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16831 | 3413 | 3276 | 35 | 98.93c | $-157.71 | $-0.05 | needs ~950 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10842 | 1209 | 1147 | 3 | 99.72c | $-3.98 | $-0.00 | needs ~1419 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16531 | 686 | 655 | 6 | 99.15c | $-64.66 | $-0.10 | needs ~623 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6575 | 6539 | 6441 | 491 | 92.73c | $-4513.81 | $-0.75 | needs ~1006 more bets with no loss |

