# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23081 coin-windows from 2026-11-10T10:30 to 2026-12-29T03:30 UTC (2831 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **336 of 23081** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15806 | 1097 | 1069 | 4 | 99.69c | $-18.02 | $-0.17 | needs ~2796 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12599 | 197 | 194 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2663 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15806 | 525 | 514 | 5 | 99.26c | $-13.19 | $-0.26 | needs ~779 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19383 | 3898 | 3855 | 38 | 98.91c | $-0.79 | $-0.00 | needs ~908 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12400 | 1480 | 1452 | 4 | 99.70c | $-11.72 | $-0.08 | needs ~2627 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19029 | 831 | 818 | 5 | 99.29c | $-1.48 | $-0.02 | needs ~736 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7666 | 7624 | 7581 | 556 | 92.78c | $-413.39 | $-0.58 | needs ~1020 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15806 | 1097 | 1038 | 4 | 99.69c | $-103.66 | $-0.10 | needs ~1743 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12599 | 197 | 187 | 0 | 99.82c | $+30.49 | $+0.16 | needs ~1235 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15806 | 525 | 469 | 5 | 99.25c | $-146.19 | $-0.30 | needs ~758 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19383 | 3898 | 3744 | 38 | 98.93c | $-3.33 | $-0.00 | needs ~822 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12400 | 1480 | 1415 | 4 | 99.70c | $-9.85 | $-0.01 | needs ~1457 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19029 | 831 | 800 | 5 | 99.31c | $+32.56 | $+0.04 | needs ~580 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7666 | 7624 | 7517 | 556 | 92.90c | $-4793.41 | $-0.68 | needs ~1094 more bets with no loss |

