# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15548 coin-windows from 2026-11-10T10:30 to 2026-12-14T15:15 UTC (1994 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **219 of 15548** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 226 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10857 | 745 | 721 | 3 | 99.67c | $-14.18 | $-0.20 | needs ~2307 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8775 | 131 | 128 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2083 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10857 | 379 | 369 | 4 | 99.25c | $-13.25 | $-0.36 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13168 | 2782 | 2750 | 26 | 98.89c | $+16.17 | $+0.06 | needs ~593 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8628 | 991 | 968 | 3 | 99.71c | $-12.54 | $-0.13 | needs ~2719 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12951 | 560 | 550 | 3 | 99.15c | $+10.41 | $+0.19 | needs ~351 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5130 | 5104 | 5070 | 367 | 92.73c | $-205.51 | $-0.43 | needs ~636 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10857 | 745 | 701 | 3 | 99.68c | $-90.84 | $-0.13 | needs ~1525 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8775 | 131 | 125 | 0 | 99.80c | $+22.85 | $+0.18 | needs ~1139 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10857 | 379 | 337 | 4 | 99.25c | $-143.84 | $-0.41 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13168 | 2782 | 2673 | 26 | 98.92c | $+148.09 | $+0.06 | needs ~554 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8628 | 991 | 943 | 3 | 99.72c | $-54.42 | $-0.06 | needs ~1608 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12951 | 560 | 534 | 3 | 99.16c | $+133.61 | $+0.25 | needs ~277 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5130 | 5104 | 5028 | 367 | 92.87c | $-2596.91 | $-0.55 | needs ~702 more bets with no loss |

