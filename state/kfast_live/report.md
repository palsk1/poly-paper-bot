# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18302 coin-windows from 2026-11-10T10:30 to 2026-12-21T13:15 UTC (2300 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **258 of 18302** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12662 | 850 | 824 | 4 | 99.69c | $-23.06 | $-0.28 | needs ~3047 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10160 | 143 | 140 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2242 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12662 | 426 | 416 | 5 | 99.27c | $-20.70 | $-0.50 | needs ~902 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15443 | 3174 | 3136 | 31 | 98.89c | $+4.58 | $+0.01 | needs ~764 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9987 | 1120 | 1095 | 3 | 99.71c | $-10.04 | $-0.09 | needs ~2549 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15174 | 635 | 623 | 4 | 99.16c | $+4.82 | $+0.08 | needs ~479 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6037 | 6003 | 5963 | 445 | 92.65c | $-324.65 | $-0.58 | needs ~830 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12662 | 850 | 795 | 4 | 99.69c | $-171.99 | $-0.21 | needs ~1985 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10160 | 143 | 135 | 0 | 99.81c | $+23.94 | $+0.18 | needs ~1168 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12662 | 426 | 381 | 5 | 99.27c | $-218.98 | $-0.56 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15443 | 3174 | 3047 | 31 | 98.92c | $+34.36 | $+0.01 | needs ~714 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9987 | 1120 | 1059 | 3 | 99.72c | $-20.97 | $-0.02 | needs ~1458 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15174 | 635 | 605 | 4 | 99.18c | $+80.54 | $+0.13 | needs ~388 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6037 | 6003 | 5907 | 445 | 92.78c | $-3866.15 | $-0.70 | needs ~900 more bets with no loss |

