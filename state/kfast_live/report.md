# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22541 coin-windows from 2026-11-10T10:30 to 2026-12-28T04:45 UTC (2771 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **326 of 22541** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15451 | 1077 | 1049 | 4 | 99.69c | $-18.30 | $-0.17 | needs ~2793 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12314 | 193 | 190 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2608 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15451 | 514 | 503 | 5 | 99.25c | $-13.81 | $-0.27 | needs ~785 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18934 | 3820 | 3777 | 36 | 98.91c | $+10.81 | $+0.03 | needs ~770 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12127 | 1454 | 1426 | 4 | 99.70c | $-11.88 | $-0.08 | needs ~2603 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18589 | 813 | 800 | 5 | 99.28c | $-1.58 | $-0.02 | needs ~723 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7492 | 7452 | 7410 | 538 | 92.77c | $-344.05 | $-0.50 | needs ~911 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15451 | 1077 | 1019 | 4 | 99.69c | $-107.93 | $-0.10 | needs ~1751 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12314 | 193 | 184 | 0 | 99.82c | $+30.17 | $+0.16 | needs ~1227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15451 | 514 | 459 | 5 | 99.25c | $-152.20 | $-0.32 | needs ~763 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18934 | 3820 | 3669 | 36 | 98.94c | $+111.03 | $+0.03 | needs ~691 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12127 | 1454 | 1389 | 4 | 99.70c | $-13.51 | $-0.01 | needs ~1457 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18589 | 813 | 782 | 5 | 99.29c | $+30.14 | $+0.04 | needs ~573 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7492 | 7452 | 7348 | 538 | 92.89c | $-4096.08 | $-0.59 | needs ~984 more bets with no loss |

