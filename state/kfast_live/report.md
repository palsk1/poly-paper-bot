# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19769 coin-windows from 2026-11-10T10:30 to 2026-12-23T16:15 UTC (2463 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **276 of 19769** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13640 | 909 | 883 | 4 | 99.69c | $-22.17 | $-0.25 | needs ~3057 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10915 | 151 | 148 | 0 | 99.81c | $+1.36 | $+0.09 | needs ~2352 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13640 | 449 | 439 | 5 | 99.28c | $-19.28 | $-0.44 | needs ~887 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16668 | 3385 | 3345 | 34 | 98.90c | $-9.70 | $-0.03 | needs ~954 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10730 | 1198 | 1172 | 3 | 99.72c | $-9.10 | $-0.08 | needs ~2553 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16370 | 677 | 664 | 5 | 99.20c | $-4.88 | $-0.07 | needs ~692 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6502 | 6467 | 6427 | 481 | 92.64c | $-361.60 | $-0.60 | needs ~898 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13640 | 909 | 854 | 4 | 99.70c | $-158.80 | $-0.18 | needs ~1967 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10915 | 151 | 143 | 0 | 99.81c | $+24.75 | $+0.17 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13640 | 449 | 402 | 5 | 99.27c | $-205.20 | $-0.49 | needs ~866 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16668 | 3385 | 3249 | 34 | 98.93c | $-103.47 | $-0.03 | needs ~892 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10730 | 1198 | 1136 | 3 | 99.72c | $-5.51 | $-0.00 | needs ~1419 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16370 | 677 | 646 | 5 | 99.22c | $-13.01 | $-0.02 | needs ~573 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6502 | 6467 | 6369 | 481 | 92.77c | $-4241.36 | $-0.71 | needs ~968 more bets with no loss |

