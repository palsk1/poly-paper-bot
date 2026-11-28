# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 8978 coin-windows from 2026-11-10T10:30 to 2026-11-28T19:45 UTC (1264 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **152 of 8978** windows. Reading the Kalshi book takes about 138 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6299 | 477 | 462 | 2 | 99.64c | $-8.45 | $-0.18 | needs ~1655 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5135 | 87 | 85 | 0 | 99.80c | $+0.85 | $+0.10 | needs ~2207 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6299 | 246 | 236 | 3 | 99.20c | $-11.53 | $-0.48 | needs ~622 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7626 | 1725 | 1708 | 24 | 98.81c | $-55.81 | $-0.33 | needs ~1207 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5065 | 635 | 618 | 3 | 99.71c | $-18.75 | $-0.30 | needs ~3043 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7510 | 353 | 346 | 2 | 99.04c | $+9.10 | $+0.26 | needs ~280 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3017 | 3001 | 2982 | 212 | 92.75c | $-87.65 | $-0.32 | needs ~393 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6299 | 477 | 449 | 2 | 99.65c | $-52.14 | $-0.11 | needs ~1163 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5135 | 87 | 82 | 0 | 99.80c | $+14.70 | $+0.18 | needs ~1213 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6299 | 246 | 214 | 3 | 99.19c | $-123.78 | $-0.56 | needs ~600 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7626 | 1725 | 1667 | 24 | 98.84c | $-563.42 | $-0.34 | needs ~1174 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5065 | 635 | 606 | 3 | 99.72c | $-141.62 | $-0.23 | needs ~1945 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7510 | 353 | 338 | 2 | 99.06c | $+109.56 | $+0.32 | needs ~236 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3017 | 3001 | 2959 | 212 | 92.88c | $-1161.93 | $-0.42 | needs ~429 more bets with no loss |

