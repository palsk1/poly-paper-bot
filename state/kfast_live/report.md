# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16160 coin-windows from 2026-11-10T10:30 to 2026-12-16T19:45 UTC (2062 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **229 of 16160** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11263 | 762 | 738 | 4 | 99.67c | $-23.95 | $-0.32 | needs ~2922 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9093 | 134 | 131 | 0 | 99.80c | $+1.33 | $+0.10 | needs ~2132 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11263 | 384 | 374 | 5 | 99.25c | $-22.88 | $-0.61 | needs ~908 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13667 | 2860 | 2827 | 28 | 98.88c | $+4.91 | $+0.02 | needs ~726 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8940 | 1011 | 987 | 3 | 99.72c | $-12.47 | $-0.13 | needs ~2756 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13445 | 579 | 568 | 4 | 99.11c | $+3.87 | $+0.07 | needs ~459 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5335 | 5307 | 5272 | 384 | 92.70c | $-220.62 | $-0.45 | needs ~662 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11263 | 762 | 718 | 4 | 99.68c | $-187.15 | $-0.26 | needs ~1971 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9093 | 134 | 128 | 0 | 99.80c | $+23.12 | $+0.18 | needs ~1151 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11263 | 384 | 341 | 5 | 99.25c | $-240.45 | $-0.68 | needs ~884 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13667 | 2860 | 2749 | 28 | 98.92c | $+34.74 | $+0.01 | needs ~686 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8940 | 1011 | 960 | 3 | 99.72c | $-52.17 | $-0.05 | needs ~1611 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13445 | 579 | 551 | 4 | 99.12c | $+67.05 | $+0.12 | needs ~380 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5335 | 5307 | 5228 | 384 | 92.84c | $-2782.03 | $-0.57 | needs ~732 more bets with no loss |

