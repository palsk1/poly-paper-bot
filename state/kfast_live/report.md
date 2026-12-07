# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 13136 coin-windows from 2026-11-10T10:30 to 2026-12-07T17:00 UTC (1726 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **189 of 13136** windows. Reading the Kalshi book takes about 142 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9285 | 651 | 631 | 2 | 99.66c | $-5.32 | $-0.08 | needs ~1642 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7534 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9285 | 337 | 327 | 3 | 99.23c | $-5.71 | $-0.17 | needs ~573 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11200 | 2400 | 2374 | 24 | 98.90c | $-4.96 | $-0.02 | needs ~795 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7419 | 881 | 862 | 3 | 99.72c | $-14.75 | $-0.17 | needs ~2900 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11021 | 484 | 475 | 3 | 99.09c | $+7.70 | $+0.16 | needs ~358 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4283 | 4258 | 4230 | 299 | 92.83c | $-138.81 | $-0.35 | needs ~517 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9285 | 651 | 614 | 2 | 99.67c | $-8.67 | $-0.01 | needs ~1079 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7534 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9285 | 337 | 298 | 3 | 99.23c | $-67.59 | $-0.22 | needs ~553 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11200 | 2400 | 2316 | 24 | 98.94c | $-60.54 | $-0.03 | needs ~763 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7419 | 881 | 839 | 3 | 99.72c | $-83.97 | $-0.10 | needs ~1749 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11021 | 484 | 460 | 3 | 99.10c | $+101.55 | $+0.22 | needs ~295 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4283 | 4258 | 4197 | 299 | 92.97c | $-1834.30 | $-0.47 | needs ~575 more bets with no loss |

