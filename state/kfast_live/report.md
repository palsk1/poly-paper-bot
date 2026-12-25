# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21047 coin-windows from 2026-11-10T10:30 to 2026-12-25T20:30 UTC (2605 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **296 of 21047** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14480 | 966 | 939 | 4 | 99.70c | $-21.46 | $-0.23 | needs ~3090 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11570 | 159 | 156 | 0 | 99.80c | $+1.45 | $+0.09 | needs ~2315 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14480 | 473 | 462 | 5 | 99.28c | $-17.96 | $-0.39 | needs ~875 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17721 | 3584 | 3541 | 35 | 98.90c | $+0.11 | $+0.00 | needs ~862 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11390 | 1283 | 1256 | 4 | 99.69c | $-14.19 | $-0.11 | needs ~2611 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17396 | 731 | 718 | 5 | 99.25c | $-4.18 | $-0.06 | needs ~726 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6949 | 6912 | 6871 | 505 | 92.68c | $-316.15 | $-0.49 | needs ~845 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14480 | 966 | 910 | 4 | 99.70c | $-147.85 | $-0.16 | needs ~1962 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11570 | 159 | 151 | 0 | 99.81c | $+26.15 | $+0.17 | needs ~1182 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14480 | 473 | 423 | 5 | 99.28c | $-192.71 | $-0.44 | needs ~855 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17721 | 3584 | 3439 | 35 | 98.93c | $-1.11 | $-0.00 | needs ~792 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11390 | 1283 | 1220 | 4 | 99.69c | $-49.88 | $-0.04 | needs ~1542 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17396 | 731 | 700 | 5 | 99.26c | $-1.79 | $-0.00 | needs ~591 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6949 | 6912 | 6813 | 505 | 92.80c | $-3795.28 | $-0.59 | needs ~915 more bets with no loss |

