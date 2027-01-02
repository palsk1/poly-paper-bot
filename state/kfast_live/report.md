# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 26120 coin-windows from 2026-11-10T10:30 to 2027-01-02T15:30 UTC (3169 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **382 of 26120** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 217 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17839 | 1196 | 1167 | 4 | 99.68c | $-15.40 | $-0.13 | needs ~2603 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14174 | 212 | 209 | 0 | 99.80c | $+2.10 | $+0.10 | needs ~2077 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17839 | 585 | 574 | 5 | 99.25c | $-8.77 | $-0.15 | needs ~714 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21905 | 4251 | 4207 | 40 | 98.91c | $+14.13 | $+0.03 | needs ~776 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13930 | 1611 | 1583 | 4 | 99.71c | $-10.78 | $-0.07 | needs ~2723 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21529 | 914 | 900 | 6 | 99.31c | $-8.26 | $-0.09 | needs ~922 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8565 | 8519 | 8474 | 618 | 92.75c | $-404.41 | $-0.51 | needs ~1024 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17839 | 1196 | 1134 | 4 | 99.69c | $-70.61 | $-0.06 | needs ~1594 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 14174 | 212 | 201 | 0 | 99.80c | $+37.08 | $+0.18 | needs ~1054 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17839 | 585 | 527 | 5 | 99.25c | $-101.97 | $-0.19 | needs ~692 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21905 | 4251 | 4082 | 40 | 98.93c | $+153.19 | $+0.04 | needs ~674 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13930 | 1611 | 1543 | 4 | 99.71c | $+10.17 | $+0.01 | needs ~1436 more bets with no loss |
| Buy now, 30 s left (z 4+) | 21529 | 914 | 881 | 6 | 99.32c | $-29.21 | $-0.03 | needs ~731 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8565 | 8519 | 8403 | 618 | 92.87c | $-4752.07 | $-0.60 | needs ~1100 more bets with no loss |

