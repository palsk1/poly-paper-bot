# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22469 coin-windows from 2026-11-10T10:30 to 2026-12-27T22:00 UTC (2763 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **326 of 22469** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15389 | 1071 | 1043 | 4 | 99.69c | $-18.39 | $-0.18 | needs ~2793 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12261 | 193 | 190 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2608 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15389 | 512 | 501 | 5 | 99.25c | $-13.90 | $-0.28 | needs ~785 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18863 | 3812 | 3769 | 36 | 98.91c | $+10.26 | $+0.03 | needs ~775 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12076 | 1450 | 1422 | 4 | 99.70c | $-11.85 | $-0.08 | needs ~2591 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18521 | 810 | 797 | 5 | 99.28c | $-1.63 | $-0.02 | needs ~722 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7481 | 7441 | 7399 | 538 | 92.76c | $-344.43 | $-0.50 | needs ~910 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15389 | 1071 | 1013 | 4 | 99.69c | $-109.30 | $-0.11 | needs ~1754 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12261 | 193 | 184 | 0 | 99.82c | $+30.17 | $+0.16 | needs ~1227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15389 | 512 | 458 | 5 | 99.25c | $-152.90 | $-0.32 | needs ~764 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18863 | 3812 | 3661 | 36 | 98.94c | $+105.22 | $+0.03 | needs ~696 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12076 | 1450 | 1385 | 4 | 99.70c | $-13.74 | $-0.01 | needs ~1454 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18521 | 810 | 779 | 5 | 99.29c | $+29.50 | $+0.04 | needs ~572 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7481 | 7441 | 7337 | 538 | 92.88c | $-4101.13 | $-0.60 | needs ~983 more bets with no loss |

