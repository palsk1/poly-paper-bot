# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 25427 coin-windows from 2026-11-10T10:30 to 2027-01-01T15:15 UTC (3092 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **372 of 25427** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17373 | 1179 | 1151 | 4 | 99.68c | $-16.01 | $-0.14 | needs ~2662 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13796 | 208 | 205 | 0 | 99.79c | $+2.09 | $+0.10 | needs ~2048 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17373 | 571 | 560 | 5 | 99.26c | $-9.91 | $-0.18 | needs ~733 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21325 | 4173 | 4130 | 40 | 98.90c | $+10.21 | $+0.02 | needs ~808 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13568 | 1579 | 1551 | 4 | 99.71c | $-10.99 | $-0.07 | needs ~2699 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20948 | 902 | 888 | 6 | 99.30c | $-8.41 | $-0.09 | needs ~915 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8372 | 8326 | 8282 | 606 | 92.77c | $-428.43 | $-0.55 | needs ~1058 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 17373 | 1179 | 1118 | 4 | 99.69c | $-78.03 | $-0.07 | needs ~1635 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13796 | 208 | 197 | 0 | 99.80c | $+36.63 | $+0.18 | needs ~1049 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 17373 | 571 | 513 | 5 | 99.25c | $-113.55 | $-0.21 | needs ~711 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 21325 | 4173 | 4007 | 40 | 98.92c | $+112.35 | $+0.03 | needs ~710 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13568 | 1579 | 1512 | 4 | 99.71c | $+5.40 | $+0.00 | needs ~1441 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20948 | 902 | 869 | 6 | 99.32c | $-31.64 | $-0.04 | needs ~728 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8372 | 8326 | 8211 | 606 | 92.89c | $-4983.76 | $-0.65 | needs ~1134 more bets with no loss |

