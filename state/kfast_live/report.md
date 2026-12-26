# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21227 coin-windows from 2026-11-10T10:30 to 2026-12-26T02:15 UTC (2625 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **302 of 21227** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14606 | 977 | 950 | 4 | 99.70c | $-21.43 | $-0.23 | needs ~3120 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11678 | 163 | 160 | 0 | 99.81c | $+1.45 | $+0.09 | needs ~2375 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14606 | 478 | 467 | 5 | 99.28c | $-17.71 | $-0.38 | needs ~874 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17869 | 3609 | 3566 | 35 | 98.91c | $+1.54 | $+0.00 | needs ~850 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11500 | 1304 | 1277 | 4 | 99.69c | $-13.93 | $-0.11 | needs ~2616 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17543 | 742 | 729 | 5 | 99.25c | $-4.10 | $-0.06 | needs ~735 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7009 | 6972 | 6931 | 508 | 92.67c | $-302.49 | $-0.47 | needs ~826 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14606 | 977 | 920 | 4 | 99.70c | $-146.61 | $-0.16 | needs ~1971 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11678 | 163 | 154 | 0 | 99.81c | $+26.48 | $+0.17 | needs ~1194 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14606 | 478 | 427 | 5 | 99.28c | $-190.41 | $-0.43 | needs ~854 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17869 | 3609 | 3464 | 35 | 98.93c | $+13.88 | $+0.00 | needs ~779 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11500 | 1304 | 1241 | 4 | 99.69c | $-45.75 | $-0.04 | needs ~1536 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17543 | 742 | 711 | 5 | 99.27c | $-0.15 | $-0.00 | needs ~596 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7009 | 6972 | 6872 | 508 | 92.80c | $-3662.79 | $-0.57 | needs ~896 more bets with no loss |

