# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18644 coin-windows from 2026-11-10T10:30 to 2026-12-22T02:30 UTC (2338 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **265 of 18644** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12881 | 868 | 842 | 4 | 99.69c | $-22.71 | $-0.27 | needs ~3033 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10324 | 146 | 143 | 0 | 99.80c | $+1.36 | $+0.10 | needs ~2272 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12881 | 433 | 423 | 5 | 99.27c | $-20.25 | $-0.48 | needs ~897 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15720 | 3230 | 3192 | 32 | 98.90c | $-2.02 | $-0.01 | needs ~847 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10148 | 1145 | 1120 | 3 | 99.71c | $-9.45 | $-0.08 | needs ~2500 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15439 | 647 | 635 | 5 | 99.17c | $-5.09 | $-0.08 | needs ~668 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6163 | 6129 | 6089 | 453 | 92.66c | $-324.70 | $-0.57 | needs ~835 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12881 | 868 | 813 | 4 | 99.69c | $-167.13 | $-0.20 | needs ~1970 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10324 | 146 | 138 | 0 | 99.81c | $+24.30 | $+0.17 | needs ~1174 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12881 | 433 | 386 | 5 | 99.27c | $-214.73 | $-0.54 | needs ~874 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15720 | 3230 | 3100 | 32 | 98.93c | $-30.02 | $-0.01 | needs ~793 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10148 | 1145 | 1084 | 3 | 99.72c | $-13.13 | $-0.01 | needs ~1421 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15439 | 647 | 617 | 5 | 99.19c | $-17.56 | $-0.03 | needs ~559 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6163 | 6129 | 6031 | 453 | 92.79c | $-3871.87 | $-0.69 | needs ~905 more bets with no loss |

