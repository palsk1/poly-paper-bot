# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24824 coin-windows from 2026-11-10T10:30 to 2026-12-31T18:30 UTC (3025 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **364 of 24824** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16964 | 1151 | 1123 | 4 | 99.69c | $-17.31 | $-0.15 | needs ~2811 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13483 | 201 | 198 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2700 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16964 | 553 | 542 | 5 | 99.27c | $-11.63 | $-0.21 | needs ~766 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20818 | 4095 | 4052 | 40 | 98.90c | $-0.56 | $-0.00 | needs ~924 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13264 | 1545 | 1517 | 4 | 99.70c | $-11.38 | $-0.08 | needs ~2696 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20446 | 875 | 861 | 6 | 99.30c | $-10.04 | $-0.12 | needs ~944 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8192 | 8146 | 8102 | 598 | 92.76c | $-463.98 | $-0.61 | needs ~1106 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16964 | 1151 | 1090 | 4 | 99.70c | $-92.77 | $-0.08 | needs ~1725 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13483 | 201 | 190 | 0 | 99.82c | $+30.87 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16964 | 553 | 495 | 5 | 99.26c | $-130.92 | $-0.26 | needs ~744 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20818 | 4095 | 3932 | 40 | 98.93c | $+2.78 | $+0.00 | needs ~827 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13264 | 1545 | 1478 | 4 | 99.71c | $-1.09 | $-0.00 | needs ~1456 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20446 | 875 | 842 | 6 | 99.32c | $-49.81 | $-0.06 | needs ~757 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8192 | 8146 | 8031 | 598 | 92.88c | $-5330.56 | $-0.71 | needs ~1181 more bets with no loss |

