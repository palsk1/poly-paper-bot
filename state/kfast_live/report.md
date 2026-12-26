# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21182 coin-windows from 2026-11-10T10:30 to 2026-12-26T01:00 UTC (2620 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **300 of 21182** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14572 | 973 | 946 | 4 | 99.70c | $-21.44 | $-0.23 | needs ~3109 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11649 | 163 | 160 | 0 | 99.81c | $+1.45 | $+0.09 | needs ~2375 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14572 | 476 | 465 | 5 | 99.28c | $-17.81 | $-0.38 | needs ~875 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17830 | 3601 | 3558 | 35 | 98.90c | $+1.18 | $+0.00 | needs ~853 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11469 | 1296 | 1269 | 4 | 99.69c | $-14.05 | $-0.11 | needs ~2617 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17506 | 741 | 728 | 5 | 99.25c | $-4.10 | $-0.06 | needs ~734 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6996 | 6959 | 6918 | 508 | 92.67c | $-309.61 | $-0.48 | needs ~836 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14572 | 973 | 916 | 4 | 99.70c | $-147.06 | $-0.16 | needs ~1968 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11649 | 163 | 154 | 0 | 99.81c | $+26.48 | $+0.17 | needs ~1194 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14572 | 476 | 426 | 5 | 99.28c | $-191.21 | $-0.43 | needs ~855 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17830 | 3601 | 3456 | 35 | 98.93c | $+10.11 | $+0.00 | needs ~782 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11469 | 1296 | 1233 | 4 | 99.69c | $-47.48 | $-0.04 | needs ~1540 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17506 | 741 | 710 | 5 | 99.27c | $-0.24 | $-0.00 | needs ~595 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6996 | 6959 | 6859 | 508 | 92.79c | $-3734.57 | $-0.58 | needs ~907 more bets with no loss |

