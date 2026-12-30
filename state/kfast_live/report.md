# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23855 coin-windows from 2026-11-10T10:30 to 2026-12-30T07:30 UTC (2917 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **351 of 23855** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16295 | 1126 | 1098 | 4 | 99.69c | $-17.41 | $-0.16 | needs ~2765 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12965 | 199 | 196 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2691 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16295 | 538 | 527 | 5 | 99.26c | $-12.38 | $-0.23 | needs ~770 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19993 | 3989 | 3946 | 38 | 98.90c | $+9.00 | $+0.02 | needs ~806 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12761 | 1515 | 1487 | 4 | 99.70c | $-11.57 | $-0.08 | needs ~2669 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19639 | 858 | 844 | 6 | 99.29c | $-10.14 | $-0.12 | needs ~929 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7936 | 7892 | 7848 | 579 | 92.76c | $-445.56 | $-0.61 | needs ~1072 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16295 | 1126 | 1066 | 4 | 99.69c | $-95.71 | $-0.09 | needs ~1715 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12965 | 199 | 188 | 0 | 99.82c | $+30.60 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16295 | 538 | 480 | 5 | 99.26c | $-138.42 | $-0.28 | needs ~748 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19993 | 3989 | 3833 | 38 | 98.93c | $+96.17 | $+0.02 | needs ~719 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12761 | 1515 | 1448 | 4 | 99.71c | $-5.43 | $-0.00 | needs ~1458 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19639 | 858 | 825 | 6 | 99.31c | $-52.24 | $-0.06 | needs ~749 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7936 | 7892 | 7781 | 579 | 92.88c | $-5129.32 | $-0.70 | needs ~1146 more bets with no loss |

