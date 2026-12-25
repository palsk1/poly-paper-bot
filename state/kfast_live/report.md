# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21137 coin-windows from 2026-11-10T10:30 to 2026-12-25T23:45 UTC (2615 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **297 of 21137** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14542 | 972 | 945 | 4 | 99.70c | $-21.44 | $-0.23 | needs ~3106 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11622 | 162 | 159 | 0 | 99.81c | $+1.45 | $+0.09 | needs ~2360 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14542 | 475 | 464 | 5 | 99.28c | $-17.86 | $-0.38 | needs ~875 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17794 | 3595 | 3552 | 35 | 98.90c | $+0.63 | $+0.00 | needs ~858 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11442 | 1292 | 1265 | 4 | 99.69c | $-14.05 | $-0.11 | needs ~2609 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17471 | 737 | 724 | 5 | 99.25c | $-4.16 | $-0.06 | needs ~732 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6980 | 6943 | 6902 | 508 | 92.67c | $-321.47 | $-0.50 | needs ~853 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14542 | 972 | 915 | 4 | 99.70c | $-147.15 | $-0.16 | needs ~1966 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11622 | 162 | 153 | 0 | 99.81c | $+26.39 | $+0.17 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14542 | 475 | 425 | 5 | 99.28c | $-191.71 | $-0.44 | needs ~855 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17794 | 3595 | 3450 | 35 | 98.93c | $+4.54 | $+0.00 | needs ~788 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11442 | 1292 | 1229 | 4 | 99.69c | $-47.84 | $-0.04 | needs ~1537 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17471 | 737 | 706 | 5 | 99.27c | $-1.07 | $-0.00 | needs ~594 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6980 | 6943 | 6843 | 508 | 92.79c | $-3849.92 | $-0.60 | needs ~924 more bets with no loss |

