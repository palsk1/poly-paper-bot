# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15350 coin-windows from 2026-11-10T10:30 to 2026-12-14T03:45 UTC (1972 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **217 of 15350** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10738 | 739 | 716 | 3 | 99.67c | $-14.19 | $-0.20 | needs ~2294 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8685 | 130 | 127 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2067 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10738 | 377 | 367 | 4 | 99.25c | $-13.35 | $-0.36 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13007 | 2747 | 2715 | 26 | 98.89c | $+12.54 | $+0.05 | needs ~630 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8538 | 980 | 957 | 3 | 99.71c | $-12.61 | $-0.13 | needs ~2702 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12794 | 551 | 541 | 3 | 99.14c | $+10.36 | $+0.19 | needs ~346 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5053 | 5027 | 4994 | 360 | 92.73c | $-187.02 | $-0.40 | needs ~606 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10738 | 739 | 696 | 3 | 99.68c | $-91.46 | $-0.13 | needs ~1522 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8685 | 130 | 124 | 0 | 99.80c | $+22.76 | $+0.18 | needs ~1135 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10738 | 377 | 335 | 4 | 99.25c | $-144.84 | $-0.42 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13007 | 2747 | 2642 | 26 | 98.92c | $+111.38 | $+0.04 | needs ~592 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8538 | 980 | 932 | 3 | 99.72c | $-55.98 | $-0.06 | needs ~1606 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12794 | 551 | 525 | 3 | 99.15c | $+132.35 | $+0.25 | needs ~274 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5053 | 5027 | 4954 | 360 | 92.87c | $-2407.52 | $-0.52 | needs ~673 more bets with no loss |

