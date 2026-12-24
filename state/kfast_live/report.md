# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19994 coin-windows from 2026-11-10T10:30 to 2026-12-24T01:45 UTC (2488 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **278 of 19994** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13787 | 919 | 893 | 4 | 99.69c | $-21.98 | $-0.25 | needs ~3050 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11029 | 152 | 149 | 0 | 99.80c | $+1.39 | $+0.09 | needs ~2313 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13787 | 455 | 445 | 5 | 99.28c | $-18.98 | $-0.43 | needs ~886 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16849 | 3422 | 3382 | 35 | 98.90c | $-14.91 | $-0.04 | needs ~1014 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10847 | 1215 | 1189 | 3 | 99.72c | $-8.86 | $-0.07 | needs ~2547 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16550 | 687 | 674 | 5 | 99.21c | $-4.73 | $-0.07 | needs ~698 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6582 | 6547 | 6507 | 489 | 92.62c | $-374.92 | $-0.62 | needs ~918 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13787 | 919 | 864 | 4 | 99.70c | $-156.44 | $-0.18 | needs ~1962 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11029 | 152 | 144 | 0 | 99.81c | $+25.01 | $+0.17 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13787 | 455 | 407 | 5 | 99.28c | $-202.36 | $-0.48 | needs ~865 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16849 | 3422 | 3285 | 35 | 98.93c | $-154.38 | $-0.05 | needs ~949 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10847 | 1215 | 1153 | 3 | 99.72c | $-2.10 | $-0.00 | needs ~1410 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16550 | 687 | 656 | 5 | 99.23c | $-10.92 | $-0.02 | needs ~576 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6582 | 6547 | 6449 | 489 | 92.75c | $-4375.22 | $-0.72 | needs ~988 more bets with no loss |

