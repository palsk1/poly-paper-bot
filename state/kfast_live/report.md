# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 26030 coin-windows from 2026-11-10T10:30 to 2027-01-02T13:00 UTC (3159 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **381 of 26030** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 217 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17783 | 1194 | 1165 | 4 | 99.68c | $-15.41 | $-0.13 | needs ~2600 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14126 | 211 | 208 | 0 | 99.80c | $+2.10 | $+0.10 | needs ~2067 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17783 | 585 | 574 | 5 | 99.25c | $-8.77 | $-0.15 | needs ~714 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21831 | 4239 | 4195 | 40 | 98.90c | $+13.74 | $+0.03 | needs ~778 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13887 | 1608 | 1580 | 4 | 99.71c | $-10.85 | $-0.07 | needs ~2729 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21458 | 914 | 900 | 6 | 99.31c | $-8.26 | $-0.09 | needs ~922 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8539 | 8493 | 8448 | 616 | 92.75c | $-399.40 | $-0.51 | needs ~1016 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17783 | 1194 | 1132 | 4 | 99.69c | $-70.88 | $-0.06 | needs ~1593 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14126 | 211 | 200 | 0 | 99.80c | $+36.99 | $+0.18 | needs ~1052 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17783 | 585 | 527 | 5 | 99.25c | $-101.97 | $-0.19 | needs ~692 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21831 | 4239 | 4071 | 40 | 98.93c | $+149.24 | $+0.04 | needs ~677 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13887 | 1608 | 1540 | 4 | 99.71c | $+9.26 | $+0.01 | needs ~1440 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21458 | 914 | 881 | 6 | 99.32c | $-29.21 | $-0.03 | needs ~731 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8539 | 8493 | 8377 | 616 | 92.87c | $-4700.32 | $-0.60 | needs ~1091 more bets with no loss |

