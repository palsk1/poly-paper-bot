# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25787 coin-windows from 2026-11-10T10:30 to 2027-01-02T04:15 UTC (3132 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **378 of 25787** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17622 | 1184 | 1156 | 4 | 99.68c | $-15.87 | $-0.14 | needs ~2652 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13996 | 209 | 206 | 0 | 99.80c | $+2.09 | $+0.10 | needs ~2058 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17622 | 580 | 569 | 5 | 99.26c | $-9.38 | $-0.16 | needs ~728 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21631 | 4218 | 4174 | 40 | 98.90c | $+12.71 | $+0.03 | needs ~786 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13764 | 1600 | 1572 | 4 | 99.71c | $-10.86 | $-0.07 | needs ~2716 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21254 | 912 | 898 | 6 | 99.30c | $-7.84 | $-0.09 | needs ~905 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8470 | 8424 | 8380 | 613 | 92.77c | $-430.28 | $-0.55 | needs ~1063 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17622 | 1184 | 1123 | 4 | 99.69c | $-76.27 | $-0.07 | needs ~1627 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13996 | 209 | 198 | 0 | 99.80c | $+36.72 | $+0.18 | needs ~1051 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17622 | 580 | 522 | 5 | 99.26c | $-108.16 | $-0.20 | needs ~706 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21631 | 4218 | 4049 | 40 | 98.93c | $+137.99 | $+0.03 | needs ~685 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13764 | 1600 | 1532 | 4 | 99.71c | $+8.47 | $+0.01 | needs ~1438 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21254 | 912 | 879 | 6 | 99.32c | $-25.18 | $-0.03 | needs ~718 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8470 | 8424 | 8309 | 613 | 92.88c | $-5005.05 | $-0.64 | needs ~1139 more bets with no loss |

