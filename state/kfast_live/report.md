# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16943 coin-windows from 2026-11-10T10:30 to 2026-12-18T10:00 UTC (2149 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **243 of 16943** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11761 | 781 | 757 | 4 | 99.68c | $-23.78 | $-0.31 | needs ~2958 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9472 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11761 | 392 | 382 | 5 | 99.25c | $-22.46 | $-0.59 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14307 | 2969 | 2935 | 30 | 98.87c | $-1.52 | $-0.01 | needs ~805 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9308 | 1042 | 1018 | 3 | 99.71c | $-11.72 | $-0.12 | needs ~2684 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14067 | 592 | 581 | 4 | 99.12c | $+4.20 | $+0.07 | needs ~462 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5593 | 5563 | 5526 | 403 | 92.64c | $-206.43 | $-0.40 | needs ~644 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11761 | 781 | 734 | 4 | 99.69c | $-184.16 | $-0.25 | needs ~1977 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9472 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11761 | 392 | 347 | 5 | 99.25c | $-236.78 | $-0.66 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14307 | 2969 | 2852 | 30 | 98.91c | $-28.73 | $-0.01 | needs ~759 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9308 | 1042 | 985 | 3 | 99.72c | $-42.82 | $-0.04 | needs ~1559 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14067 | 592 | 564 | 4 | 99.14c | $+71.23 | $+0.13 | needs ~381 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5593 | 5563 | 5478 | 403 | 92.78c | $-2663.43 | $-0.52 | needs ~713 more bets with no loss |

