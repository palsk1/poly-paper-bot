# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19814 coin-windows from 2026-11-10T10:30 to 2026-12-23T18:45 UTC (2468 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **277 of 19814** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13669 | 910 | 884 | 4 | 99.69c | $-22.16 | $-0.25 | needs ~3059 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10937 | 151 | 148 | 0 | 99.81c | $+1.36 | $+0.09 | needs ~2352 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13669 | 450 | 440 | 5 | 99.28c | $-19.23 | $-0.44 | needs ~887 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16702 | 3390 | 3350 | 34 | 98.90c | $-9.32 | $-0.03 | needs ~950 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10752 | 1199 | 1173 | 3 | 99.72c | $-9.10 | $-0.08 | needs ~2555 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16405 | 679 | 666 | 5 | 99.20c | $-4.86 | $-0.07 | needs ~693 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6517 | 6482 | 6442 | 483 | 92.63c | $-364.35 | $-0.61 | needs ~901 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13669 | 910 | 855 | 4 | 99.70c | $-158.70 | $-0.18 | needs ~1968 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10937 | 151 | 143 | 0 | 99.81c | $+24.75 | $+0.17 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13669 | 450 | 403 | 5 | 99.27c | $-204.70 | $-0.49 | needs ~866 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16702 | 3390 | 3253 | 34 | 98.93c | $-99.68 | $-0.03 | needs ~887 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10752 | 1199 | 1137 | 3 | 99.72c | $-5.42 | $-0.00 | needs ~1420 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16405 | 679 | 648 | 5 | 99.22c | $-12.65 | $-0.02 | needs ~574 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6517 | 6482 | 6384 | 483 | 92.76c | $-4268.63 | $-0.71 | needs ~971 more bets with no loss |

