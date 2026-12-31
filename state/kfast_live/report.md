# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24494 coin-windows from 2026-11-10T10:30 to 2026-12-31T04:00 UTC (2988 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **361 of 24494** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16727 | 1144 | 1116 | 4 | 99.69c | $-17.33 | $-0.16 | needs ~2796 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13305 | 201 | 198 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2700 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16727 | 551 | 540 | 5 | 99.26c | $-11.73 | $-0.22 | needs ~767 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20535 | 4072 | 4029 | 40 | 98.90c | $-3.14 | $-0.01 | needs ~951 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13088 | 1540 | 1512 | 4 | 99.70c | $-11.38 | $-0.08 | needs ~2687 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20164 | 867 | 853 | 6 | 99.30c | $-10.08 | $-0.12 | needs ~937 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8114 | 8068 | 8024 | 592 | 92.77c | $-462.47 | $-0.62 | needs ~1103 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16727 | 1144 | 1083 | 4 | 99.70c | $-93.58 | $-0.09 | needs ~1722 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13305 | 201 | 190 | 0 | 99.82c | $+30.87 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16727 | 551 | 493 | 5 | 99.26c | $-131.92 | $-0.26 | needs ~745 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20535 | 4072 | 3910 | 40 | 98.93c | $-23.81 | $-0.01 | needs ~855 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13088 | 1540 | 1473 | 4 | 99.71c | $-1.54 | $-0.00 | needs ~1454 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20164 | 867 | 834 | 6 | 99.31c | $-50.90 | $-0.06 | needs ~753 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8114 | 8068 | 7953 | 592 | 92.88c | $-5313.03 | $-0.71 | needs ~1177 more bets with no loss |

