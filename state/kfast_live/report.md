# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12578 coin-windows from 2026-11-10T10:30 to 2026-12-06T19:00 UTC (1664 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **183 of 12578** windows. Reading the Kalshi book takes about 140 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8877 | 638 | 619 | 2 | 99.66c | $-5.39 | $-0.09 | needs ~1622 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7201 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8877 | 333 | 323 | 3 | 99.23c | $-5.91 | $-0.18 | needs ~573 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10717 | 2332 | 2306 | 24 | 98.89c | $-9.78 | $-0.04 | needs ~837 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7087 | 858 | 839 | 3 | 99.71c | $-14.87 | $-0.18 | needs ~2851 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10540 | 473 | 464 | 3 | 99.07c | $+7.63 | $+0.17 | needs ~351 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4132 | 4108 | 4081 | 291 | 92.83c | $-160.52 | $-0.42 | needs ~546 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8877 | 638 | 602 | 2 | 99.66c | $-10.33 | $-0.02 | needs ~1074 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7201 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8877 | 333 | 294 | 3 | 99.22c | $-69.59 | $-0.23 | needs ~553 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10717 | 2332 | 2253 | 24 | 98.93c | $-109.90 | $-0.05 | needs ~809 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7087 | 858 | 817 | 3 | 99.72c | $-86.86 | $-0.11 | needs ~1737 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10540 | 473 | 450 | 3 | 99.09c | $+100.06 | $+0.22 | needs ~292 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4132 | 4108 | 4048 | 291 | 92.97c | $-2033.78 | $-0.54 | needs ~601 more bets with no loss |

