# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16115 coin-windows from 2026-11-10T10:30 to 2026-12-16T18:30 UTC (2057 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **229 of 16115** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11230 | 761 | 737 | 4 | 99.67c | $-23.95 | $-0.32 | needs ~2918 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9066 | 134 | 131 | 0 | 99.80c | $+1.33 | $+0.10 | needs ~2132 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11230 | 384 | 374 | 5 | 99.25c | $-22.88 | $-0.61 | needs ~908 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13629 | 2857 | 2824 | 28 | 98.88c | $+4.81 | $+0.02 | needs ~727 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8915 | 1011 | 987 | 3 | 99.72c | $-12.47 | $-0.13 | needs ~2756 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13407 | 577 | 566 | 4 | 99.11c | $+3.82 | $+0.07 | needs ~459 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5324 | 5296 | 5261 | 384 | 92.69c | $-226.60 | $-0.46 | needs ~670 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11230 | 761 | 717 | 4 | 99.68c | $-187.24 | $-0.26 | needs ~1969 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9066 | 134 | 128 | 0 | 99.80c | $+23.12 | $+0.18 | needs ~1151 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11230 | 384 | 341 | 5 | 99.25c | $-240.45 | $-0.68 | needs ~884 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13629 | 2857 | 2746 | 28 | 98.91c | $+33.69 | $+0.01 | needs ~686 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8915 | 1011 | 960 | 3 | 99.72c | $-52.17 | $-0.05 | needs ~1611 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13407 | 577 | 549 | 4 | 99.12c | $+66.41 | $+0.12 | needs ~380 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5324 | 5296 | 5217 | 384 | 92.84c | $-2839.93 | $-0.58 | needs ~740 more bets with no loss |

