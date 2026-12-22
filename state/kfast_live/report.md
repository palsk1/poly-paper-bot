# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18716 coin-windows from 2026-11-10T10:30 to 2026-12-22T04:30 UTC (2346 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **265 of 18716** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12939 | 872 | 846 | 4 | 99.69c | $-22.65 | $-0.27 | needs ~3033 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10375 | 146 | 143 | 0 | 99.80c | $+1.36 | $+0.10 | needs ~2272 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12939 | 436 | 426 | 5 | 99.27c | $-20.10 | $-0.47 | needs ~897 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15786 | 3240 | 3202 | 32 | 98.90c | $-1.51 | $-0.00 | needs ~843 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10197 | 1151 | 1126 | 3 | 99.71c | $-9.41 | $-0.08 | needs ~2506 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15505 | 650 | 638 | 5 | 99.18c | $-5.06 | $-0.08 | needs ~670 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6179 | 6145 | 6105 | 453 | 92.66c | $-315.14 | $-0.55 | needs ~822 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12939 | 872 | 817 | 4 | 99.69c | $-166.22 | $-0.20 | needs ~1969 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10375 | 146 | 138 | 0 | 99.81c | $+24.30 | $+0.17 | needs ~1174 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12939 | 436 | 389 | 5 | 99.27c | $-213.18 | $-0.53 | needs ~873 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15786 | 3240 | 3110 | 32 | 98.93c | $-24.55 | $-0.01 | needs ~788 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10197 | 1151 | 1090 | 3 | 99.72c | $-12.27 | $-0.01 | needs ~1421 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15505 | 650 | 620 | 5 | 99.19c | $-17.01 | $-0.03 | needs ~560 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6179 | 6145 | 6047 | 453 | 92.79c | $-3776.05 | $-0.67 | needs ~891 more bets with no loss |

