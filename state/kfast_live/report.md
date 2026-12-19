# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17672 coin-windows from 2026-11-10T10:30 to 2026-12-19T20:15 UTC (2230 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **252 of 17672** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12244 | 813 | 788 | 4 | 99.68c | $-23.48 | $-0.30 | needs ~3007 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9846 | 141 | 138 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12244 | 411 | 401 | 5 | 99.26c | $-21.49 | $-0.53 | needs ~906 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14912 | 3073 | 3037 | 31 | 98.88c | $-3.81 | $-0.01 | needs ~845 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9671 | 1083 | 1058 | 3 | 99.72c | $-11.14 | $-0.11 | needs ~2669 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14663 | 614 | 602 | 4 | 99.14c | $+4.61 | $+0.08 | needs ~468 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5825 | 5793 | 5755 | 426 | 92.60c | $-255.02 | $-0.48 | needs ~718 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12244 | 813 | 761 | 4 | 99.69c | $-178.96 | $-0.23 | needs ~1984 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9846 | 141 | 133 | 0 | 99.81c | $+23.67 | $+0.18 | needs ~1165 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12244 | 411 | 366 | 5 | 99.26c | $-227.01 | $-0.60 | needs ~882 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14912 | 3073 | 2950 | 31 | 98.91c | $-50.86 | $-0.02 | needs ~796 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9671 | 1083 | 1023 | 3 | 99.72c | $-34.34 | $-0.03 | needs ~1534 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14663 | 614 | 584 | 4 | 99.16c | $+76.73 | $+0.13 | needs ~382 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5825 | 5793 | 5701 | 426 | 92.74c | $-3165.28 | $-0.59 | needs ~787 more bets with no loss |

