# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19949 coin-windows from 2026-11-10T10:30 to 2026-12-23T22:30 UTC (2483 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **280 of 19949** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13750 | 911 | 885 | 4 | 99.69c | $-22.16 | $-0.25 | needs ~3062 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11006 | 152 | 149 | 0 | 99.81c | $+1.36 | $+0.09 | needs ~2368 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13750 | 451 | 441 | 5 | 99.28c | $-19.18 | $-0.43 | needs ~887 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16806 | 3411 | 3371 | 35 | 98.90c | $-15.26 | $-0.05 | needs ~1015 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10822 | 1208 | 1182 | 3 | 99.72c | $-9.04 | $-0.08 | needs ~2564 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16506 | 686 | 673 | 6 | 99.14c | $-10.09 | $-0.15 | needs ~738 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6570 | 6534 | 6494 | 491 | 92.61c | $-393.60 | $-0.65 | needs ~944 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13750 | 911 | 856 | 4 | 99.70c | $-158.61 | $-0.18 | needs ~1969 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11006 | 152 | 144 | 0 | 99.81c | $+24.84 | $+0.17 | needs ~1195 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13750 | 451 | 404 | 5 | 99.27c | $-204.20 | $-0.49 | needs ~865 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16806 | 3411 | 3274 | 35 | 98.93c | $-158.09 | $-0.05 | needs ~950 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10822 | 1208 | 1146 | 3 | 99.72c | $-4.07 | $-0.00 | needs ~1419 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16506 | 686 | 655 | 6 | 99.15c | $-64.66 | $-0.10 | needs ~623 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6570 | 6534 | 6436 | 491 | 92.73c | $-4560.17 | $-0.76 | needs ~1013 more bets with no loss |

