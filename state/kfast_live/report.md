# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 9104 coin-windows from 2026-11-10T10:30 to 2026-11-29T01:15 UTC (1278 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **155 of 9104** windows. Reading the Kalshi book takes about 139 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6377 | 488 | 473 | 2 | 99.63c | $-7.78 | $-0.16 | needs ~1574 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5195 | 88 | 86 | 0 | 99.80c | $+0.88 | $+0.10 | needs ~2168 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6377 | 253 | 243 | 3 | 99.18c | $-10.73 | $-0.44 | needs ~603 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7733 | 1764 | 1747 | 24 | 98.81c | $-52.11 | $-0.30 | needs ~1176 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5124 | 645 | 628 | 3 | 99.71c | $-18.55 | $-0.30 | needs ~3027 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7615 | 368 | 361 | 2 | 99.05c | $+10.14 | $+0.28 | needs ~269 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3073 | 3056 | 3037 | 213 | 92.81c | $-79.77 | $-0.28 | needs ~386 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 6377 | 488 | 460 | 2 | 99.64c | $-44.79 | $-0.10 | needs ~1112 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 5195 | 88 | 83 | 0 | 99.80c | $+14.98 | $+0.18 | needs ~1204 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 6377 | 253 | 220 | 3 | 99.17c | $-116.16 | $-0.51 | needs ~581 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 7733 | 1764 | 1705 | 24 | 98.84c | $-526.51 | $-0.31 | needs ~1143 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5124 | 645 | 616 | 3 | 99.72c | $-138.92 | $-0.22 | needs ~1933 more bets with no loss |
| Buy now, 30 s left (z 4+) | 7615 | 368 | 353 | 2 | 99.07c | $+120.63 | $+0.34 | needs ~226 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3073 | 3056 | 3014 | 213 | 92.95c | $-1085.19 | $-0.38 | needs ~423 more bets with no loss |

