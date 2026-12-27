# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21965 coin-windows from 2026-11-10T10:30 to 2026-12-27T05:15 UTC (2707 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **320 of 21965** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15074 | 1046 | 1018 | 4 | 99.68c | $-18.64 | $-0.18 | needs ~2770 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12025 | 182 | 179 | 0 | 99.81c | $+1.52 | $+0.09 | needs ~2526 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15074 | 505 | 494 | 5 | 99.25c | $-14.28 | $-0.29 | needs ~787 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18465 | 3744 | 3701 | 36 | 98.90c | $+4.84 | $+0.01 | needs ~827 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11837 | 1402 | 1374 | 4 | 99.69c | $-12.57 | $-0.09 | needs ~2606 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18129 | 790 | 777 | 5 | 99.27c | $-2.03 | $-0.03 | needs ~716 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7305 | 7266 | 7224 | 522 | 92.76c | $-298.28 | $-0.44 | needs ~835 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15074 | 1046 | 988 | 4 | 99.69c | $-113.63 | $-0.11 | needs ~1752 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12025 | 182 | 173 | 0 | 99.82c | $+28.82 | $+0.16 | needs ~1216 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15074 | 505 | 452 | 5 | 99.25c | $-156.63 | $-0.33 | needs ~766 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18465 | 3744 | 3595 | 36 | 98.93c | $+50.94 | $+0.01 | needs ~749 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11837 | 1402 | 1337 | 4 | 99.70c | $-24.30 | $-0.02 | needs ~1482 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18129 | 790 | 759 | 5 | 99.28c | $+24.07 | $+0.03 | needs ~571 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7305 | 7266 | 7162 | 522 | 92.88c | $-3627.90 | $-0.54 | needs ~906 more bets with no loss |

