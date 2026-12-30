# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23828 coin-windows from 2026-11-10T10:30 to 2026-12-30T05:00 UTC (2914 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **353 of 23828** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16274 | 1126 | 1098 | 4 | 99.69c | $-17.41 | $-0.16 | needs ~2765 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12955 | 199 | 196 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2691 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16274 | 539 | 528 | 5 | 99.26c | $-12.33 | $-0.23 | needs ~770 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19969 | 3991 | 3948 | 38 | 98.90c | $+9.90 | $+0.03 | needs ~795 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12750 | 1513 | 1485 | 4 | 99.70c | $-11.54 | $-0.08 | needs ~2661 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19614 | 860 | 846 | 6 | 99.29c | $-9.98 | $-0.12 | needs ~926 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7931 | 7887 | 7843 | 579 | 92.75c | $-440.94 | $-0.60 | needs ~1063 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16274 | 1126 | 1066 | 4 | 99.69c | $-95.71 | $-0.09 | needs ~1715 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12955 | 199 | 188 | 0 | 99.82c | $+30.60 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16274 | 539 | 481 | 5 | 99.26c | $-137.92 | $-0.28 | needs ~748 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19969 | 3991 | 3836 | 38 | 98.93c | $+105.07 | $+0.03 | needs ~709 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12750 | 1513 | 1446 | 4 | 99.71c | $-5.34 | $-0.00 | needs ~1455 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19614 | 860 | 827 | 6 | 99.31c | $-50.59 | $-0.06 | needs ~746 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7931 | 7887 | 7776 | 579 | 92.87c | $-5082.96 | $-0.70 | needs ~1137 more bets with no loss |

