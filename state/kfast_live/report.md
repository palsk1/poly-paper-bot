# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21542 coin-windows from 2026-11-10T10:30 to 2026-12-26T14:30 UTC (2660 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **310 of 21542** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14789 | 1001 | 973 | 4 | 99.70c | $-20.77 | $-0.21 | needs ~3051 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11815 | 173 | 170 | 0 | 99.81c | $+1.46 | $+0.09 | needs ~2505 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14789 | 482 | 471 | 5 | 99.27c | $-16.98 | $-0.36 | needs ~852 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18110 | 3658 | 3615 | 35 | 98.91c | $+5.85 | $+0.02 | needs ~808 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11630 | 1342 | 1315 | 4 | 99.69c | $-13.73 | $-0.10 | needs ~2663 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17782 | 761 | 748 | 5 | 99.26c | $-3.38 | $-0.05 | needs ~731 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7146 | 7108 | 7066 | 513 | 92.71c | $-283.46 | $-0.43 | needs ~804 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14789 | 1001 | 943 | 4 | 99.70c | $-138.02 | $-0.14 | needs ~1920 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11815 | 173 | 164 | 0 | 99.82c | $+27.47 | $+0.17 | needs ~1219 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14789 | 482 | 431 | 5 | 99.27c | $-183.09 | $-0.41 | needs ~831 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18110 | 3658 | 3513 | 35 | 98.94c | $+58.48 | $+0.02 | needs ~736 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11630 | 1342 | 1278 | 4 | 99.70c | $-40.55 | $-0.03 | needs ~1541 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17782 | 761 | 730 | 5 | 99.28c | $+8.40 | $+0.01 | needs ~589 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7146 | 7108 | 7007 | 513 | 92.83c | $-3474.11 | $-0.53 | needs ~874 more bets with no loss |

