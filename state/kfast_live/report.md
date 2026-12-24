# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19949 coin-windows from 2026-11-10T10:30 to 2026-12-24T00:30 UTC (2483 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **278 of 19949** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13753 | 913 | 887 | 4 | 99.69c | $-22.08 | $-0.25 | needs ~3051 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11008 | 151 | 148 | 0 | 99.81c | $+1.36 | $+0.09 | needs ~2352 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13753 | 451 | 441 | 5 | 99.28c | $-19.18 | $-0.43 | needs ~887 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16807 | 3408 | 3368 | 34 | 98.90c | $-6.64 | $-0.02 | needs ~921 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10825 | 1211 | 1185 | 3 | 99.72c | $-8.88 | $-0.07 | needs ~2542 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16508 | 686 | 673 | 5 | 99.21c | $-4.74 | $-0.07 | needs ~697 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6567 | 6532 | 6492 | 488 | 92.62c | $-370.12 | $-0.61 | needs ~910 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13753 | 913 | 858 | 4 | 99.70c | $-157.69 | $-0.18 | needs ~1963 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11008 | 151 | 143 | 0 | 99.81c | $+24.75 | $+0.17 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13753 | 451 | 404 | 5 | 99.27c | $-204.15 | $-0.49 | needs ~865 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16807 | 3408 | 3271 | 34 | 98.93c | $-72.09 | $-0.02 | needs ~857 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10825 | 1211 | 1149 | 3 | 99.72c | $-2.64 | $-0.00 | needs ~1410 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16508 | 686 | 655 | 5 | 99.23c | $-11.10 | $-0.02 | needs ~576 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6567 | 6532 | 6434 | 488 | 92.74c | $-4327.61 | $-0.72 | needs ~979 more bets with no loss |

