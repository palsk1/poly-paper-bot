# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22199 coin-windows from 2026-11-10T10:30 to 2026-12-27T13:00 UTC (2733 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **323 of 22199** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15214 | 1058 | 1030 | 4 | 99.68c | $-18.52 | $-0.18 | needs ~2781 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12128 | 188 | 185 | 0 | 99.82c | $+1.53 | $+0.08 | needs ~2593 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15214 | 506 | 495 | 5 | 99.25c | $-14.19 | $-0.29 | needs ~786 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18646 | 3776 | 3733 | 36 | 98.90c | $+8.00 | $+0.02 | needs ~795 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11941 | 1431 | 1403 | 4 | 99.69c | $-12.18 | $-0.09 | needs ~2604 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18309 | 801 | 788 | 5 | 99.27c | $-1.79 | $-0.02 | needs ~719 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7392 | 7353 | 7311 | 530 | 92.75c | $-317.18 | $-0.47 | needs ~865 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15214 | 1058 | 1000 | 4 | 99.69c | $-111.50 | $-0.11 | needs ~1753 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12128 | 188 | 179 | 0 | 99.82c | $+29.45 | $+0.16 | needs ~1227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15214 | 506 | 453 | 5 | 99.25c | $-155.77 | $-0.33 | needs ~765 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18646 | 3776 | 3627 | 36 | 98.93c | $+81.95 | $+0.02 | needs ~718 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11941 | 1431 | 1366 | 4 | 99.70c | $-18.29 | $-0.01 | needs ~1468 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18309 | 801 | 770 | 5 | 99.29c | $+27.21 | $+0.04 | needs ~571 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7392 | 7353 | 7249 | 530 | 92.87c | $-3824.47 | $-0.56 | needs ~938 more bets with no loss |

