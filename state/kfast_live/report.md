# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21362 coin-windows from 2026-11-10T10:30 to 2026-12-26T07:45 UTC (2640 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **303 of 21362** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14688 | 991 | 964 | 4 | 99.70c | $-21.40 | $-0.22 | needs ~3159 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11739 | 173 | 170 | 0 | 99.81c | $+1.46 | $+0.09 | needs ~2505 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14688 | 478 | 467 | 5 | 99.28c | $-17.71 | $-0.38 | needs ~874 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17979 | 3629 | 3586 | 35 | 98.91c | $+2.89 | $+0.01 | needs ~838 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11555 | 1324 | 1297 | 4 | 99.69c | $-13.84 | $-0.11 | needs ~2643 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17653 | 750 | 737 | 5 | 99.26c | $-4.03 | $-0.05 | needs ~741 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7069 | 7031 | 6990 | 509 | 92.70c | $-287.68 | $-0.44 | needs ~808 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14688 | 991 | 934 | 4 | 99.71c | $-145.09 | $-0.15 | needs ~1983 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11739 | 173 | 164 | 0 | 99.82c | $+27.47 | $+0.17 | needs ~1219 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14688 | 478 | 427 | 5 | 99.28c | $-190.41 | $-0.43 | needs ~854 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17979 | 3629 | 3484 | 35 | 98.94c | $+27.77 | $+0.01 | needs ~767 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11555 | 1324 | 1260 | 4 | 99.70c | $-43.13 | $-0.03 | needs ~1540 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17653 | 750 | 719 | 5 | 99.28c | $+1.14 | $+0.00 | needs ~599 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7069 | 7031 | 6931 | 509 | 92.82c | $-3513.90 | $-0.54 | needs ~878 more bets with no loss |

