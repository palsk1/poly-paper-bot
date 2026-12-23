# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19859 coin-windows from 2026-11-10T10:30 to 2026-12-23T20:00 UTC (2473 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **278 of 19859** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13689 | 910 | 884 | 4 | 99.69c | $-22.16 | $-0.25 | needs ~3059 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10954 | 151 | 148 | 0 | 99.81c | $+1.36 | $+0.09 | needs ~2352 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13689 | 450 | 440 | 5 | 99.28c | $-19.23 | $-0.44 | needs ~887 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16734 | 3399 | 3359 | 34 | 98.90c | $-7.36 | $-0.02 | needs ~927 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10771 | 1204 | 1178 | 3 | 99.72c | $-9.07 | $-0.08 | needs ~2561 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16436 | 682 | 669 | 5 | 99.21c | $-4.77 | $-0.07 | needs ~694 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6540 | 6505 | 6465 | 486 | 92.62c | $-372.63 | $-0.62 | needs ~913 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13689 | 910 | 855 | 4 | 99.70c | $-158.70 | $-0.18 | needs ~1968 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10954 | 151 | 143 | 0 | 99.81c | $+24.75 | $+0.17 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13689 | 450 | 403 | 5 | 99.27c | $-204.70 | $-0.49 | needs ~866 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16734 | 3399 | 3262 | 34 | 98.93c | $-79.58 | $-0.02 | needs ~864 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10771 | 1204 | 1142 | 3 | 99.72c | $-4.70 | $-0.00 | needs ~1419 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16436 | 682 | 651 | 5 | 99.22c | $-11.73 | $-0.02 | needs ~574 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6540 | 6505 | 6407 | 486 | 92.75c | $-4351.09 | $-0.73 | needs ~983 more bets with no loss |

