# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12713 coin-windows from 2026-11-10T10:30 to 2026-12-07T01:00 UTC (1679 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **186 of 12713** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8975 | 643 | 623 | 2 | 99.66c | $-5.39 | $-0.09 | needs ~1632 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7288 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8975 | 334 | 324 | 3 | 99.23c | $-5.86 | $-0.18 | needs ~573 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10835 | 2352 | 2326 | 24 | 98.89c | $-7.49 | $-0.03 | needs ~813 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7175 | 868 | 849 | 3 | 99.72c | $-14.85 | $-0.17 | needs ~2880 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10656 | 477 | 468 | 3 | 99.08c | $+7.65 | $+0.16 | needs ~353 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4170 | 4146 | 4118 | 292 | 92.83c | $-144.83 | $-0.38 | needs ~522 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8975 | 643 | 606 | 2 | 99.66c | $-9.89 | $-0.02 | needs ~1076 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7288 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8975 | 334 | 295 | 3 | 99.22c | $-69.09 | $-0.23 | needs ~553 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10835 | 2352 | 2272 | 24 | 98.93c | $-86.81 | $-0.04 | needs ~784 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7175 | 868 | 826 | 3 | 99.72c | $-85.85 | $-0.10 | needs ~1745 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10656 | 477 | 453 | 3 | 99.09c | $+100.53 | $+0.22 | needs ~293 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4170 | 4146 | 4085 | 292 | 92.97c | $-1883.89 | $-0.49 | needs ~578 more bets with no loss |

