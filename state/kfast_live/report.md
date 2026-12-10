# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 14027 coin-windows from 2026-11-10T10:30 to 2026-12-10T04:00 UTC (1825 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **195 of 14027** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9866 | 668 | 648 | 2 | 99.66c | $-5.16 | $-0.08 | needs ~1662 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7997 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9866 | 346 | 336 | 3 | 99.24c | $-5.24 | $-0.16 | needs ~571 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11931 | 2513 | 2487 | 24 | 98.92c | $+3.16 | $+0.01 | needs ~722 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7863 | 897 | 877 | 3 | 99.72c | $-14.70 | $-0.17 | needs ~2937 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11739 | 499 | 490 | 3 | 99.11c | $+7.83 | $+0.16 | needs ~366 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4568 | 4542 | 4512 | 321 | 92.75c | $-136.32 | $-0.32 | needs ~518 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9866 | 668 | 630 | 2 | 99.67c | $-5.93 | $-0.01 | needs ~1084 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7997 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9866 | 346 | 306 | 3 | 99.23c | $-63.24 | $-0.20 | needs ~552 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11931 | 2513 | 2426 | 24 | 98.95c | $+18.74 | $+0.01 | needs ~690 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7863 | 897 | 853 | 3 | 99.72c | $-82.23 | $-0.10 | needs ~1756 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11739 | 499 | 475 | 3 | 99.13c | $+103.98 | $+0.22 | needs ~301 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4568 | 4542 | 4476 | 321 | 92.90c | $-1853.31 | $-0.44 | needs ~579 more bets with no loss |

