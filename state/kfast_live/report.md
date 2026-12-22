# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18734 coin-windows from 2026-11-10T10:30 to 2026-12-22T05:45 UTC (2348 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **265 of 18734** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12955 | 875 | 849 | 4 | 99.69c | $-22.53 | $-0.27 | needs ~3018 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10385 | 147 | 144 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2288 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12955 | 437 | 427 | 5 | 99.27c | $-20.02 | $-0.47 | needs ~895 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15804 | 3242 | 3204 | 32 | 98.90c | $-1.38 | $-0.00 | needs ~842 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10209 | 1152 | 1127 | 3 | 99.71c | $-9.39 | $-0.08 | needs ~2505 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15524 | 653 | 641 | 5 | 99.18c | $-5.06 | $-0.08 | needs ~674 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6182 | 6148 | 6108 | 454 | 92.67c | $-330.02 | $-0.58 | needs ~845 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12955 | 875 | 820 | 4 | 99.69c | $-164.96 | $-0.20 | needs ~1961 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10385 | 147 | 139 | 0 | 99.81c | $+24.39 | $+0.17 | needs ~1177 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12955 | 437 | 390 | 5 | 99.27c | $-212.35 | $-0.53 | needs ~872 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15804 | 3242 | 3112 | 32 | 98.93c | $-23.39 | $-0.01 | needs ~787 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10209 | 1152 | 1091 | 3 | 99.72c | $-12.08 | $-0.01 | needs ~1420 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15524 | 653 | 623 | 5 | 99.20c | $-16.74 | $-0.03 | needs ~562 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6182 | 6148 | 6050 | 454 | 92.80c | $-3924.35 | $-0.69 | needs ~915 more bets with no loss |

