# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23945 coin-windows from 2026-11-10T10:30 to 2026-12-30T10:00 UTC (2927 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **351 of 23945** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16358 | 1129 | 1101 | 4 | 99.69c | $-17.40 | $-0.16 | needs ~2771 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13014 | 199 | 196 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2691 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16358 | 539 | 528 | 5 | 99.26c | $-12.33 | $-0.23 | needs ~770 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20069 | 3999 | 3956 | 38 | 98.90c | $+10.04 | $+0.03 | needs ~795 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12810 | 1518 | 1490 | 4 | 99.70c | $-11.49 | $-0.08 | needs ~2663 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19710 | 859 | 845 | 6 | 99.29c | $-10.13 | $-0.12 | needs ~930 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7962 | 7918 | 7874 | 580 | 92.76c | $-440.89 | $-0.60 | needs ~1066 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16358 | 1129 | 1068 | 4 | 99.69c | $-95.43 | $-0.09 | needs ~1715 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13014 | 199 | 188 | 0 | 99.82c | $+30.60 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16358 | 539 | 481 | 5 | 99.26c | $-137.92 | $-0.28 | needs ~748 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20069 | 3999 | 3842 | 38 | 98.93c | $+106.68 | $+0.03 | needs ~707 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12810 | 1518 | 1451 | 4 | 99.71c | $-4.42 | $-0.00 | needs ~1453 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19710 | 859 | 826 | 6 | 99.31c | $-52.06 | $-0.06 | needs ~749 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7962 | 7918 | 7806 | 580 | 92.88c | $-5083.15 | $-0.69 | needs ~1140 more bets with no loss |

