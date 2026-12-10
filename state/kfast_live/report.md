# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14369 coin-windows from 2026-11-10T10:30 to 2026-12-10T23:30 UTC (1863 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **200 of 14369** windows. Reading the Kalshi book takes about 146 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10075 | 682 | 662 | 2 | 99.67c | $-5.07 | $-0.08 | needs ~1683 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8144 | 109 | 107 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2220 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10075 | 350 | 340 | 3 | 99.24c | $-5.04 | $-0.15 | needs ~570 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12208 | 2582 | 2554 | 24 | 98.92c | $+9.63 | $+0.04 | needs ~654 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8008 | 913 | 891 | 3 | 99.72c | $-14.40 | $-0.16 | needs ~2907 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12011 | 510 | 500 | 3 | 99.13c | $+7.86 | $+0.16 | needs ~374 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4703 | 4677 | 4647 | 332 | 92.78c | $-168.18 | $-0.39 | needs ~573 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10075 | 682 | 644 | 2 | 99.67c | $-3.92 | $-0.01 | needs ~1090 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8144 | 109 | 104 | 0 | 99.81c | $+18.53 | $+0.18 | needs ~1196 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10075 | 350 | 310 | 3 | 99.24c | $-61.20 | $-0.19 | needs ~551 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12208 | 2582 | 2490 | 24 | 98.95c | $+82.62 | $+0.03 | needs ~622 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8008 | 913 | 867 | 3 | 99.72c | $-77.95 | $-0.09 | needs ~1731 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12011 | 510 | 485 | 3 | 99.14c | $+105.11 | $+0.21 | needs ~304 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4703 | 4677 | 4610 | 332 | 92.93c | $-2188.20 | $-0.51 | needs ~636 more bets with no loss |

