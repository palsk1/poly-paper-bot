# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22604 coin-windows from 2026-11-10T10:30 to 2026-12-28T03:30 UTC (2778 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **328 of 22604** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15479 | 1079 | 1051 | 4 | 99.69c | $-18.30 | $-0.17 | needs ~2798 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12337 | 193 | 190 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2608 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15479 | 516 | 505 | 5 | 99.25c | $-13.71 | $-0.27 | needs ~784 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18976 | 3833 | 3790 | 36 | 98.91c | $+11.35 | $+0.03 | needs ~766 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12150 | 1457 | 1429 | 4 | 99.70c | $-11.88 | $-0.08 | needs ~2608 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18625 | 813 | 800 | 5 | 99.28c | $-1.62 | $-0.02 | needs ~724 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7527 | 7487 | 7445 | 540 | 92.78c | $-345.80 | $-0.50 | needs ~915 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15479 | 1079 | 1021 | 4 | 99.69c | $-107.75 | $-0.10 | needs ~1753 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12337 | 193 | 184 | 0 | 99.82c | $+30.17 | $+0.16 | needs ~1227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15479 | 516 | 461 | 5 | 99.25c | $-151.20 | $-0.32 | needs ~763 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18976 | 3833 | 3682 | 36 | 98.94c | $+116.49 | $+0.03 | needs ~687 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12150 | 1457 | 1392 | 4 | 99.70c | $-13.24 | $-0.01 | needs ~1458 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18625 | 813 | 782 | 5 | 99.29c | $+29.86 | $+0.04 | needs ~573 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7527 | 7487 | 7383 | 540 | 92.90c | $-4113.82 | $-0.59 | needs ~989 more bets with no loss |

