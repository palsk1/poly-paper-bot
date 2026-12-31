# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24932 coin-windows from 2026-11-10T10:30 to 2026-12-31T22:15 UTC (3037 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **367 of 24932** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17037 | 1155 | 1127 | 4 | 99.69c | $-17.24 | $-0.15 | needs ~2808 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13542 | 202 | 199 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2713 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17037 | 554 | 543 | 5 | 99.27c | $-11.58 | $-0.21 | needs ~766 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20906 | 4109 | 4066 | 40 | 98.90c | $+3.49 | $+0.01 | needs ~876 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13321 | 1551 | 1523 | 4 | 99.71c | $-11.34 | $-0.07 | needs ~2701 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20535 | 879 | 865 | 6 | 99.31c | $-9.94 | $-0.12 | needs ~945 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8227 | 8181 | 8137 | 599 | 92.76c | $-446.40 | $-0.59 | needs ~1080 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17037 | 1155 | 1094 | 4 | 99.70c | $-91.77 | $-0.08 | needs ~1722 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13542 | 202 | 191 | 0 | 99.82c | $+30.96 | $+0.16 | needs ~1240 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17037 | 554 | 496 | 5 | 99.26c | $-130.37 | $-0.25 | needs ~744 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20906 | 4109 | 3944 | 40 | 98.92c | $+43.59 | $+0.01 | needs ~779 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13321 | 1551 | 1484 | 4 | 99.71c | $-0.18 | $-0.00 | needs ~1455 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20535 | 879 | 846 | 6 | 99.32c | $-48.57 | $-0.06 | needs ~757 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8227 | 8181 | 8066 | 599 | 92.87c | $-5154.93 | $-0.68 | needs ~1154 more bets with no loss |

