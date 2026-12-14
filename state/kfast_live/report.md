# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15368 coin-windows from 2026-11-10T10:30 to 2026-12-14T04:15 UTC (1974 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **217 of 15368** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10746 | 740 | 717 | 3 | 99.67c | $-14.18 | $-0.20 | needs ~2295 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8691 | 130 | 127 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2067 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10746 | 377 | 367 | 4 | 99.25c | $-13.35 | $-0.36 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13021 | 2754 | 2722 | 26 | 98.89c | $+12.88 | $+0.05 | needs ~627 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8544 | 981 | 958 | 3 | 99.71c | $-12.60 | $-0.13 | needs ~2703 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12807 | 553 | 543 | 3 | 99.14c | $+10.39 | $+0.19 | needs ~347 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5064 | 5038 | 5005 | 360 | 92.74c | $-185.76 | $-0.40 | needs ~606 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10746 | 740 | 697 | 3 | 99.68c | $-91.28 | $-0.13 | needs ~1522 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8691 | 130 | 124 | 0 | 99.80c | $+22.76 | $+0.18 | needs ~1135 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10746 | 377 | 335 | 4 | 99.25c | $-144.84 | $-0.42 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13021 | 2754 | 2649 | 26 | 98.92c | $+115.18 | $+0.04 | needs ~590 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8544 | 981 | 933 | 3 | 99.72c | $-55.80 | $-0.06 | needs ~1605 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12807 | 553 | 527 | 3 | 99.15c | $+132.80 | $+0.25 | needs ~274 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5064 | 5038 | 4965 | 360 | 92.89c | $-2394.50 | $-0.51 | needs ~672 more bets with no loss |

