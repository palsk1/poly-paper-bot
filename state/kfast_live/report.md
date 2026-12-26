# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21272 coin-windows from 2026-11-10T10:30 to 2026-12-26T03:30 UTC (2630 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **302 of 21272** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14634 | 979 | 952 | 4 | 99.70c | $-21.43 | $-0.23 | needs ~3127 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11700 | 164 | 161 | 0 | 99.81c | $+1.45 | $+0.09 | needs ~2390 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14634 | 478 | 467 | 5 | 99.28c | $-17.71 | $-0.38 | needs ~874 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17905 | 3613 | 3570 | 35 | 98.91c | $+1.65 | $+0.00 | needs ~850 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11519 | 1307 | 1280 | 4 | 99.69c | $-13.93 | $-0.11 | needs ~2622 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17580 | 743 | 730 | 5 | 99.25c | $-4.08 | $-0.06 | needs ~735 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7024 | 6987 | 6946 | 508 | 92.68c | $-295.63 | $-0.46 | needs ~817 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14634 | 979 | 922 | 4 | 99.71c | $-146.43 | $-0.16 | needs ~1973 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11700 | 164 | 155 | 0 | 99.81c | $+26.57 | $+0.17 | needs ~1197 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14634 | 478 | 427 | 5 | 99.28c | $-190.41 | $-0.43 | needs ~854 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17905 | 3613 | 3468 | 35 | 98.93c | $+15.07 | $+0.00 | needs ~779 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11519 | 1307 | 1244 | 4 | 99.69c | $-45.48 | $-0.04 | needs ~1537 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17580 | 743 | 712 | 5 | 99.27c | $+0.05 | $+0.00 | needs ~596 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7024 | 6987 | 6886 | 508 | 92.80c | $-3594.28 | $-0.56 | needs ~886 more bets with no loss |

