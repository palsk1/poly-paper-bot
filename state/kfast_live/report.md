# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20669 coin-windows from 2026-11-10T10:30 to 2026-12-25T08:15 UTC (2563 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **290 of 20669** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14216 | 946 | 919 | 4 | 99.69c | $-21.73 | $-0.24 | needs ~3083 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11368 | 156 | 153 | 0 | 99.81c | $+1.40 | $+0.09 | needs ~2357 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14216 | 466 | 456 | 5 | 99.28c | $-18.34 | $-0.40 | needs ~881 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17395 | 3529 | 3487 | 35 | 98.90c | $-3.21 | $-0.01 | needs ~890 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11186 | 1253 | 1226 | 3 | 99.72c | $-8.48 | $-0.07 | needs ~2557 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17082 | 719 | 706 | 5 | 99.24c | $-4.25 | $-0.06 | needs ~716 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6828 | 6791 | 6750 | 505 | 92.66c | $-388.57 | $-0.62 | needs ~948 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14216 | 946 | 890 | 4 | 99.70c | $-152.05 | $-0.17 | needs ~1968 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11368 | 156 | 148 | 0 | 99.81c | $+25.46 | $+0.17 | needs ~1194 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14216 | 466 | 418 | 5 | 99.28c | $-196.20 | $-0.45 | needs ~860 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17395 | 3529 | 3388 | 35 | 98.93c | $-35.47 | $-0.01 | needs ~823 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11186 | 1253 | 1190 | 3 | 99.72c | $+4.78 | $+0.00 | needs ~1394 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17082 | 719 | 688 | 5 | 99.25c | $-3.46 | $-0.00 | needs ~585 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6828 | 6791 | 6692 | 505 | 92.78c | $-4517.58 | $-0.72 | needs ~1019 more bets with no loss |

