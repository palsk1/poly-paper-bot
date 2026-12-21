# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18410 coin-windows from 2026-11-10T10:30 to 2026-12-21T18:30 UTC (2312 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **261 of 18410** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12722 | 856 | 830 | 4 | 99.69c | $-22.92 | $-0.28 | needs ~3037 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10200 | 143 | 140 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2242 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12722 | 428 | 418 | 5 | 99.27c | $-20.58 | $-0.49 | needs ~901 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15522 | 3189 | 3151 | 31 | 98.89c | $+5.98 | $+0.02 | needs ~750 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10024 | 1125 | 1100 | 3 | 99.71c | $-9.72 | $-0.09 | needs ~2502 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15251 | 638 | 626 | 4 | 99.17c | $+4.83 | $+0.08 | needs ~481 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6082 | 6048 | 6008 | 449 | 92.63c | $-327.40 | $-0.58 | needs ~834 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12722 | 856 | 801 | 4 | 99.69c | $-170.16 | $-0.21 | needs ~1978 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10200 | 143 | 135 | 0 | 99.81c | $+23.94 | $+0.18 | needs ~1168 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12722 | 428 | 383 | 5 | 99.27c | $-217.69 | $-0.55 | needs ~879 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15522 | 3189 | 3060 | 31 | 98.92c | $+48.48 | $+0.02 | needs ~699 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10024 | 1125 | 1064 | 3 | 99.71c | $-17.41 | $-0.02 | needs ~1432 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15251 | 638 | 608 | 4 | 99.18c | $+80.90 | $+0.13 | needs ~389 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6082 | 6048 | 5951 | 449 | 92.77c | $-3897.95 | $-0.70 | needs ~904 more bets with no loss |

