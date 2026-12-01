# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10283 coin-windows from 2026-11-10T10:30 to 2026-12-01T03:15 UTC (1409 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **170 of 10283** windows. Reading the Kalshi book takes about 139 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7229 | 568 | 551 | 2 | 99.64c | $-6.12 | $-0.11 | needs ~1550 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5889 | 101 | 99 | 0 | 99.79c | $+1.04 | $+0.10 | needs ~2095 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7229 | 300 | 290 | 3 | 99.21c | $-7.90 | $-0.27 | needs ~588 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8753 | 1999 | 1979 | 24 | 98.84c | $-32.32 | $-0.16 | needs ~1015 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5804 | 748 | 731 | 3 | 99.70c | $-15.67 | $-0.21 | needs ~2665 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8611 | 426 | 418 | 3 | 99.03c | $+5.38 | $+0.13 | needs ~363 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3466 | 3445 | 3424 | 243 | 92.88c | $-141.21 | $-0.44 | needs ~499 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7229 | 568 | 536 | 2 | 99.65c | $-23.01 | $-0.04 | needs ~1067 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5889 | 101 | 96 | 0 | 99.80c | $+17.63 | $+0.18 | needs ~1166 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7229 | 300 | 264 | 3 | 99.20c | $-88.21 | $-0.32 | needs ~567 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 8753 | 1999 | 1933 | 24 | 98.87c | $-329.54 | $-0.17 | needs ~981 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5804 | 748 | 715 | 3 | 99.70c | $-103.58 | $-0.14 | needs ~1707 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8611 | 426 | 407 | 3 | 99.05c | $+76.58 | $+0.19 | needs ~307 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3466 | 3445 | 3396 | 243 | 93.02c | $-1745.66 | $-0.55 | needs ~543 more bets with no loss |

