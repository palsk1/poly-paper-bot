# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17312 coin-windows from 2026-11-10T10:30 to 2026-12-19T03:45 UTC (2190 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **249 of 17312** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12021 | 792 | 768 | 4 | 99.68c | $-23.71 | $-0.31 | needs ~2985 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9680 | 141 | 138 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12021 | 402 | 392 | 5 | 99.26c | $-21.96 | $-0.56 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14616 | 3012 | 2978 | 30 | 98.88c | $+1.52 | $+0.01 | needs ~779 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9510 | 1055 | 1030 | 3 | 99.71c | $-11.45 | $-0.11 | needs ~2659 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14376 | 600 | 588 | 4 | 99.12c | $+4.49 | $+0.08 | needs ~460 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5699 | 5669 | 5632 | 418 | 92.61c | $-263.54 | $-0.50 | needs ~729 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12021 | 792 | 742 | 4 | 99.69c | $-182.80 | $-0.24 | needs ~1984 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9680 | 141 | 133 | 0 | 99.81c | $+23.67 | $+0.18 | needs ~1165 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12021 | 402 | 357 | 5 | 99.26c | $-231.78 | $-0.63 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14616 | 3012 | 2891 | 30 | 98.91c | $+2.36 | $+0.00 | needs ~731 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9510 | 1055 | 997 | 3 | 99.72c | $-39.34 | $-0.04 | needs ~1542 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14376 | 600 | 571 | 4 | 99.14c | $+74.47 | $+0.13 | needs ~378 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5699 | 5669 | 5580 | 418 | 92.74c | $-3244.76 | $-0.62 | needs ~798 more bets with no loss |

