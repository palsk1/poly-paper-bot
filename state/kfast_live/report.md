# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22541 coin-windows from 2026-11-10T10:30 to 2026-12-28T01:45 UTC (2771 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **326 of 22541** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15446 | 1076 | 1048 | 4 | 99.69c | $-18.31 | $-0.17 | needs ~2792 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12311 | 193 | 190 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2608 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15446 | 515 | 504 | 5 | 99.25c | $-13.76 | $-0.27 | needs ~784 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18933 | 3824 | 3781 | 36 | 98.91c | $+10.74 | $+0.03 | needs ~772 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12125 | 1454 | 1426 | 4 | 99.70c | $-11.89 | $-0.08 | needs ~2604 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18584 | 811 | 798 | 5 | 99.28c | $-1.62 | $-0.02 | needs ~722 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7497 | 7457 | 7415 | 538 | 92.78c | $-343.50 | $-0.50 | needs ~910 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15446 | 1076 | 1018 | 4 | 99.69c | $-108.11 | $-0.10 | needs ~1751 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12311 | 193 | 184 | 0 | 99.82c | $+30.17 | $+0.16 | needs ~1227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15446 | 515 | 460 | 5 | 99.25c | $-151.70 | $-0.32 | needs ~763 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18933 | 3824 | 3673 | 36 | 98.94c | $+110.66 | $+0.03 | needs ~692 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12125 | 1454 | 1389 | 4 | 99.70c | $-13.60 | $-0.01 | needs ~1458 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18584 | 811 | 780 | 5 | 99.29c | $+29.68 | $+0.04 | needs ~572 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7497 | 7457 | 7353 | 538 | 92.90c | $-4090.30 | $-0.59 | needs ~984 more bets with no loss |

