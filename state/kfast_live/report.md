# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 13046 coin-windows from 2026-11-10T10:30 to 2026-12-07T14:30 UTC (1716 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **188 of 13046** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9223 | 649 | 629 | 2 | 99.66c | $-5.35 | $-0.08 | needs ~1641 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7482 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9223 | 337 | 327 | 3 | 99.23c | $-5.71 | $-0.17 | needs ~573 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11123 | 2390 | 2364 | 24 | 98.90c | $-5.61 | $-0.02 | needs ~800 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7371 | 881 | 862 | 3 | 99.72c | $-14.75 | $-0.17 | needs ~2900 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10942 | 484 | 475 | 3 | 99.09c | $+7.70 | $+0.16 | needs ~358 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4255 | 4230 | 4202 | 298 | 92.82c | $-144.52 | $-0.37 | needs ~524 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9223 | 649 | 612 | 2 | 99.67c | $-9.04 | $-0.01 | needs ~1079 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7482 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9223 | 337 | 298 | 3 | 99.23c | $-67.59 | $-0.22 | needs ~553 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11123 | 2390 | 2307 | 24 | 98.93c | $-67.52 | $-0.03 | needs ~770 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7371 | 881 | 839 | 3 | 99.72c | $-83.97 | $-0.10 | needs ~1749 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10942 | 484 | 460 | 3 | 99.10c | $+101.55 | $+0.22 | needs ~295 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4255 | 4230 | 4169 | 298 | 92.96c | $-1891.44 | $-0.48 | needs ~582 more bets with no loss |

