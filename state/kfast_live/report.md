# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25805 coin-windows from 2026-11-10T10:30 to 2027-01-02T04:45 UTC (3134 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **378 of 25805** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17638 | 1186 | 1158 | 4 | 99.68c | $-15.87 | $-0.14 | needs ~2656 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14011 | 211 | 208 | 0 | 99.80c | $+2.09 | $+0.10 | needs ~2078 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17638 | 580 | 569 | 5 | 99.26c | $-9.38 | $-0.16 | needs ~728 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21648 | 4218 | 4174 | 40 | 98.90c | $+12.71 | $+0.03 | needs ~786 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13774 | 1601 | 1573 | 4 | 99.71c | $-10.86 | $-0.07 | needs ~2718 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21271 | 912 | 898 | 6 | 99.30c | $-7.84 | $-0.09 | needs ~905 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8473 | 8427 | 8383 | 613 | 92.77c | $-428.97 | $-0.55 | needs ~1061 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17638 | 1186 | 1125 | 4 | 99.69c | $-76.09 | $-0.07 | needs ~1629 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14011 | 211 | 200 | 0 | 99.80c | $+36.90 | $+0.18 | needs ~1055 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17638 | 580 | 522 | 5 | 99.26c | $-108.16 | $-0.20 | needs ~706 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21648 | 4218 | 4049 | 40 | 98.93c | $+137.99 | $+0.03 | needs ~685 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13774 | 1601 | 1533 | 4 | 99.71c | $+8.56 | $+0.01 | needs ~1438 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21271 | 912 | 879 | 6 | 99.32c | $-25.18 | $-0.03 | needs ~718 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8473 | 8427 | 8312 | 613 | 92.88c | $-4991.72 | $-0.64 | needs ~1138 more bets with no loss |

