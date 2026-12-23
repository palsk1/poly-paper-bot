# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19589 coin-windows from 2026-11-10T10:30 to 2026-12-23T10:45 UTC (2443 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **276 of 19589** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13532 | 902 | 876 | 4 | 99.69c | $-22.17 | $-0.25 | needs ~3033 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10833 | 150 | 147 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2336 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13532 | 449 | 439 | 5 | 99.28c | $-19.28 | $-0.44 | needs ~887 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16522 | 3359 | 3319 | 34 | 98.90c | $-11.16 | $-0.03 | needs ~965 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10652 | 1189 | 1163 | 3 | 99.71c | $-9.11 | $-0.08 | needs ~2535 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16229 | 674 | 661 | 5 | 99.20c | $-4.85 | $-0.07 | needs ~688 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6435 | 6400 | 6360 | 476 | 92.64c | $-358.38 | $-0.60 | needs ~891 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13532 | 902 | 847 | 4 | 99.70c | $-159.43 | $-0.19 | needs ~1958 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10833 | 150 | 142 | 0 | 99.81c | $+24.66 | $+0.17 | needs ~1188 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13532 | 449 | 402 | 5 | 99.27c | $-205.20 | $-0.49 | needs ~866 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16522 | 3359 | 3224 | 34 | 98.93c | $-118.88 | $-0.04 | needs ~905 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10652 | 1189 | 1127 | 3 | 99.72c | $-6.36 | $-0.01 | needs ~1415 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16229 | 674 | 643 | 5 | 99.22c | $-12.95 | $-0.02 | needs ~570 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6435 | 6400 | 6302 | 476 | 92.77c | $-4210.12 | $-0.71 | needs ~961 more bets with no loss |

