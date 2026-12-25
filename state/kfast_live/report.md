# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20624 coin-windows from 2026-11-10T10:30 to 2026-12-25T04:00 UTC (2558 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **289 of 20624** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14195 | 941 | 914 | 4 | 99.69c | $-21.73 | $-0.24 | needs ~3066 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11350 | 154 | 151 | 0 | 99.80c | $+1.40 | $+0.09 | needs ~2326 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14195 | 464 | 454 | 5 | 99.28c | $-18.44 | $-0.41 | needs ~881 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17365 | 3524 | 3482 | 35 | 98.90c | $-5.46 | $-0.02 | needs ~918 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11168 | 1248 | 1221 | 3 | 99.72c | $-8.66 | $-0.07 | needs ~2579 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17055 | 712 | 699 | 5 | 99.23c | $-4.23 | $-0.06 | needs ~708 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6803 | 6766 | 6725 | 504 | 92.65c | $-392.84 | $-0.63 | needs ~953 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14195 | 941 | 884 | 4 | 99.70c | $-152.56 | $-0.17 | needs ~1960 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11350 | 154 | 146 | 0 | 99.81c | $+25.28 | $+0.17 | needs ~1188 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14195 | 464 | 416 | 5 | 99.28c | $-197.20 | $-0.46 | needs ~861 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17365 | 3524 | 3383 | 35 | 98.93c | $-58.33 | $-0.02 | needs ~851 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11168 | 1248 | 1185 | 3 | 99.73c | $+2.49 | $+0.00 | needs ~1408 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17055 | 712 | 681 | 5 | 99.24c | $-3.91 | $-0.01 | needs ~580 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6803 | 6766 | 6666 | 504 | 92.78c | $-4560.56 | $-0.73 | needs ~1023 more bets with no loss |

