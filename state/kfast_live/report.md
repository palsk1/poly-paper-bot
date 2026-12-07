# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12893 coin-windows from 2026-11-10T10:30 to 2026-12-07T06:45 UTC (1699 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **186 of 12893** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9111 | 646 | 626 | 2 | 99.66c | $-5.37 | $-0.09 | needs ~1637 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7395 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9111 | 335 | 325 | 3 | 99.23c | $-5.81 | $-0.18 | needs ~573 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10993 | 2377 | 2351 | 24 | 98.90c | $-5.93 | $-0.03 | needs ~800 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7284 | 874 | 855 | 3 | 99.72c | $-14.80 | $-0.17 | needs ~2888 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10811 | 481 | 472 | 3 | 99.08c | $+7.68 | $+0.16 | needs ~356 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4214 | 4189 | 4161 | 294 | 92.84c | $-140.01 | $-0.36 | needs ~517 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9111 | 646 | 609 | 2 | 99.67c | $-9.49 | $-0.02 | needs ~1078 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7395 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9111 | 335 | 296 | 3 | 99.22c | $-68.59 | $-0.22 | needs ~553 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10993 | 2377 | 2295 | 24 | 98.93c | $-71.00 | $-0.03 | needs ~771 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7284 | 874 | 832 | 3 | 99.72c | $-84.93 | $-0.10 | needs ~1746 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10811 | 481 | 457 | 3 | 99.10c | $+101.10 | $+0.22 | needs ~294 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4214 | 4189 | 4128 | 294 | 92.98c | $-1841.20 | $-0.48 | needs ~574 more bets with no loss |

