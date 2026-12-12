# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14855 coin-windows from 2026-11-10T10:30 to 2026-12-12T19:30 UTC (1917 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **208 of 14855** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10398 | 715 | 693 | 3 | 99.67c | $-14.70 | $-0.21 | needs ~2317 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8399 | 123 | 120 | 0 | 99.81c | $+1.09 | $+0.09 | needs ~2417 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10398 | 365 | 355 | 4 | 99.25c | $-14.17 | $-0.40 | needs ~745 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12600 | 2676 | 2646 | 26 | 98.91c | $+0.57 | $+0.00 | needs ~765 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8252 | 945 | 922 | 3 | 99.72c | $-14.03 | $-0.15 | needs ~2916 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12397 | 528 | 518 | 3 | 99.14c | $+8.61 | $+0.17 | needs ~370 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4884 | 4858 | 4826 | 350 | 92.74c | $-206.33 | $-0.46 | needs ~632 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10398 | 715 | 675 | 3 | 99.68c | $-97.86 | $-0.14 | needs ~1545 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8399 | 123 | 117 | 0 | 99.81c | $+19.98 | $+0.17 | needs ~1237 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10398 | 365 | 324 | 4 | 99.24c | $-152.77 | $-0.46 | needs ~724 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12600 | 2676 | 2575 | 26 | 98.94c | $-7.32 | $-0.00 | needs ~727 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8252 | 945 | 897 | 3 | 99.73c | $-71.97 | $-0.08 | needs ~1719 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12397 | 528 | 502 | 3 | 99.15c | $+113.82 | $+0.22 | needs ~297 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4884 | 4858 | 4789 | 350 | 92.89c | $-2588.07 | $-0.58 | needs ~698 more bets with no loss |

