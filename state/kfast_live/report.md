# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 13289 coin-windows from 2026-11-10T10:30 to 2026-12-08T06:00 UTC (1743 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **190 of 13289** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9385 | 656 | 636 | 2 | 99.66c | $-5.23 | $-0.08 | needs ~1641 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7615 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9385 | 340 | 330 | 3 | 99.23c | $-5.54 | $-0.17 | needs ~572 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11323 | 2424 | 2398 | 24 | 98.90c | $-1.88 | $-0.01 | needs ~761 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7497 | 885 | 866 | 3 | 99.72c | $-14.73 | $-0.17 | needs ~2908 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11141 | 488 | 479 | 3 | 99.09c | $+7.72 | $+0.16 | needs ~360 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4339 | 4314 | 4286 | 303 | 92.81c | $-133.63 | $-0.33 | needs ~510 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9385 | 656 | 618 | 2 | 99.67c | $-7.65 | $-0.01 | needs ~1078 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7615 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9385 | 340 | 300 | 3 | 99.23c | $-66.24 | $-0.21 | needs ~552 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11323 | 2424 | 2340 | 24 | 98.93c | $-32.42 | $-0.01 | needs ~733 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7497 | 885 | 843 | 3 | 99.72c | $-83.43 | $-0.10 | needs ~1751 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11141 | 488 | 464 | 3 | 99.11c | $+102.09 | $+0.22 | needs ~297 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4339 | 4314 | 4252 | 303 | 92.95c | $-1792.76 | $-0.45 | needs ~569 more bets with no loss |

