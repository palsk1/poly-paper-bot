# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18017 coin-windows from 2026-11-10T10:30 to 2026-12-20T19:15 UTC (2269 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **255 of 18017** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12457 | 838 | 813 | 5 | 99.68c | $-33.04 | $-0.41 | needs ~3618 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10003 | 142 | 139 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2226 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12457 | 422 | 412 | 6 | 99.27c | $-30.82 | $-0.75 | needs ~1078 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15199 | 3143 | 3105 | 32 | 98.89c | $-8.58 | $-0.03 | needs ~907 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9830 | 1109 | 1084 | 4 | 99.72c | $-20.66 | $-0.19 | needs ~3376 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14934 | 626 | 614 | 4 | 99.15c | $+4.68 | $+0.08 | needs ~476 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5955 | 5923 | 5884 | 436 | 92.63c | $-282.10 | $-0.51 | needs ~764 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12457 | 838 | 786 | 5 | 99.69c | $-272.75 | $-0.34 | needs ~2420 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10003 | 142 | 134 | 0 | 99.81c | $+23.85 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12457 | 422 | 377 | 6 | 99.26c | $-320.23 | $-0.82 | needs ~1053 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15199 | 3143 | 3018 | 32 | 98.92c | $-96.41 | $-0.03 | needs ~854 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9830 | 1109 | 1048 | 4 | 99.72c | $-127.80 | $-0.12 | needs ~2022 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14934 | 626 | 596 | 4 | 99.17c | $+78.45 | $+0.13 | needs ~387 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5955 | 5923 | 5830 | 436 | 92.77c | $-3437.95 | $-0.63 | needs ~833 more bets with no loss |

