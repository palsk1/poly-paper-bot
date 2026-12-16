# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 16187 coin-windows from 2026-11-10T10:30 to 2026-12-16T20:30 UTC (2065 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **230 of 16187** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11283 | 763 | 739 | 4 | 99.67c | $-23.93 | $-0.32 | needs ~2921 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9108 | 134 | 131 | 0 | 99.80c | $+1.33 | $+0.10 | needs ~2132 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11283 | 385 | 375 | 5 | 99.25c | $-22.83 | $-0.61 | needs ~908 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13689 | 2863 | 2830 | 28 | 98.88c | $+4.98 | $+0.02 | needs ~726 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8954 | 1011 | 987 | 3 | 99.72c | $-12.47 | $-0.13 | needs ~2756 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13466 | 579 | 568 | 4 | 99.11c | $+3.87 | $+0.07 | needs ~459 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5343 | 5315 | 5280 | 386 | 92.68c | $-228.48 | $-0.46 | needs ~673 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11283 | 763 | 719 | 4 | 99.68c | $-186.96 | $-0.26 | needs ~1971 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9108 | 134 | 128 | 0 | 99.80c | $+23.12 | $+0.18 | needs ~1151 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11283 | 385 | 341 | 5 | 99.25c | $-240.22 | $-0.68 | needs ~884 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 13689 | 2863 | 2752 | 28 | 98.92c | $+35.57 | $+0.01 | needs ~685 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8954 | 1011 | 960 | 3 | 99.72c | $-52.17 | $-0.05 | needs ~1611 more bets with no loss |
| Buy now, 30 s left (z 4+) | 13466 | 579 | 551 | 4 | 99.12c | $+67.05 | $+0.12 | needs ~380 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5343 | 5315 | 5236 | 386 | 92.83c | $-2863.10 | $-0.58 | needs ~743 more bets with no loss |

