# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20201 coin-windows from 2026-11-10T10:30 to 2026-12-24T12:45 UTC (2511 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **285 of 20201** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13905 | 933 | 907 | 4 | 99.69c | $-21.76 | $-0.24 | needs ~3050 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11112 | 154 | 151 | 0 | 99.80c | $+1.40 | $+0.09 | needs ~2326 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13905 | 460 | 450 | 5 | 99.28c | $-18.64 | $-0.41 | needs ~882 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17004 | 3459 | 3417 | 35 | 98.90c | $-11.60 | $-0.03 | needs ~979 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10925 | 1222 | 1195 | 3 | 99.72c | $-8.83 | $-0.07 | needs ~2554 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16702 | 697 | 684 | 5 | 99.22c | $-4.69 | $-0.07 | needs ~707 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6676 | 6641 | 6601 | 495 | 92.64c | $-379.40 | $-0.62 | needs ~929 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13905 | 933 | 878 | 4 | 99.70c | $-153.48 | $-0.17 | needs ~1958 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11112 | 154 | 146 | 0 | 99.81c | $+25.28 | $+0.17 | needs ~1188 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13905 | 460 | 412 | 5 | 99.28c | $-199.20 | $-0.47 | needs ~861 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17004 | 3459 | 3319 | 35 | 98.93c | $-120.45 | $-0.04 | needs ~913 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10925 | 1222 | 1159 | 3 | 99.72c | $-1.21 | $-0.00 | needs ~1409 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16702 | 697 | 666 | 5 | 99.24c | $-9.71 | $-0.01 | needs ~582 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6676 | 6641 | 6543 | 495 | 92.77c | $-4424.23 | $-0.72 | needs ~999 more bets with no loss |

