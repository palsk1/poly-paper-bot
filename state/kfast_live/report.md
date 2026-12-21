# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18455 coin-windows from 2026-11-10T10:30 to 2026-12-21T19:45 UTC (2317 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **262 of 18455** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12752 | 857 | 831 | 4 | 99.69c | $-22.92 | $-0.28 | needs ~3041 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10224 | 143 | 140 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2242 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12752 | 428 | 418 | 5 | 99.27c | $-20.58 | $-0.49 | needs ~901 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15561 | 3197 | 3159 | 31 | 98.89c | $+6.17 | $+0.02 | needs ~750 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10047 | 1129 | 1104 | 3 | 99.71c | $-9.59 | $-0.09 | needs ~2488 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15290 | 640 | 628 | 4 | 99.17c | $+4.84 | $+0.08 | needs ~483 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6097 | 6063 | 6023 | 449 | 92.65c | $-325.11 | $-0.58 | needs ~833 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12752 | 857 | 802 | 4 | 99.69c | $-170.07 | $-0.21 | needs ~1979 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10224 | 143 | 135 | 0 | 99.81c | $+23.94 | $+0.18 | needs ~1168 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12752 | 428 | 383 | 5 | 99.27c | $-217.69 | $-0.55 | needs ~879 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15561 | 3197 | 3068 | 31 | 98.92c | $+50.67 | $+0.02 | needs ~698 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10047 | 1129 | 1068 | 3 | 99.71c | $-15.85 | $-0.01 | needs ~1423 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15290 | 640 | 610 | 4 | 99.18c | $+81.17 | $+0.13 | needs ~390 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6097 | 6063 | 5966 | 449 | 92.78c | $-3874.40 | $-0.69 | needs ~902 more bets with no loss |

