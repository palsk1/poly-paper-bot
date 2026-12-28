# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22496 coin-windows from 2026-11-10T10:30 to 2026-12-28T00:30 UTC (2766 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **326 of 22496** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15414 | 1075 | 1047 | 4 | 99.69c | $-18.31 | $-0.17 | needs ~2789 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12285 | 193 | 190 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2608 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15414 | 514 | 503 | 5 | 99.25c | $-13.81 | $-0.27 | needs ~785 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18893 | 3816 | 3773 | 36 | 98.91c | $+10.59 | $+0.03 | needs ~772 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12098 | 1450 | 1422 | 4 | 99.70c | $-11.90 | $-0.08 | needs ~2598 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18547 | 810 | 797 | 5 | 99.28c | $-1.62 | $-0.02 | needs ~721 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7484 | 7444 | 7402 | 538 | 92.77c | $-347.00 | $-0.50 | needs ~915 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15414 | 1075 | 1017 | 4 | 99.69c | $-108.20 | $-0.11 | needs ~1750 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12285 | 193 | 184 | 0 | 99.82c | $+30.17 | $+0.16 | needs ~1227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15414 | 514 | 459 | 5 | 99.25c | $-152.20 | $-0.32 | needs ~763 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18893 | 3816 | 3665 | 36 | 98.94c | $+108.79 | $+0.03 | needs ~692 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12098 | 1450 | 1385 | 4 | 99.70c | $-14.05 | $-0.01 | needs ~1457 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18547 | 810 | 779 | 5 | 99.29c | $+29.59 | $+0.04 | needs ~572 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7484 | 7444 | 7340 | 538 | 92.89c | $-4125.67 | $-0.60 | needs ~988 more bets with no loss |

