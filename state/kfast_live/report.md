# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25310 coin-windows from 2026-11-10T10:30 to 2027-01-01T12:00 UTC (3079 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **370 of 25310** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17287 | 1173 | 1145 | 4 | 99.68c | $-16.04 | $-0.14 | needs ~2653 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13728 | 206 | 203 | 0 | 99.79c | $+2.09 | $+0.10 | needs ~2028 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17287 | 569 | 558 | 5 | 99.26c | $-10.01 | $-0.18 | needs ~734 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21220 | 4163 | 4120 | 40 | 98.90c | $+7.98 | $+0.02 | needs ~833 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13504 | 1576 | 1548 | 4 | 99.71c | $-11.00 | $-0.07 | needs ~2695 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20845 | 898 | 884 | 6 | 99.30c | $-8.42 | $-0.10 | needs ~911 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8345 | 8299 | 8255 | 605 | 92.77c | $-435.34 | $-0.57 | needs ~1068 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17287 | 1173 | 1112 | 4 | 99.69c | $-78.77 | $-0.07 | needs ~1633 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13728 | 206 | 195 | 0 | 99.80c | $+36.45 | $+0.18 | needs ~1044 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17287 | 569 | 511 | 5 | 99.25c | $-114.55 | $-0.22 | needs ~712 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21220 | 4163 | 3997 | 40 | 98.92c | $+89.83 | $+0.02 | needs ~735 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13504 | 1576 | 1509 | 4 | 99.71c | $+5.04 | $+0.00 | needs ~1440 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20845 | 898 | 865 | 6 | 99.31c | $-32.04 | $-0.04 | needs ~726 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8345 | 8299 | 8184 | 605 | 92.88c | $-5050.04 | $-0.66 | needs ~1143 more bets with no loss |

