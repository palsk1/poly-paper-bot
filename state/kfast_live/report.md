# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21425 coin-windows from 2026-11-10T10:30 to 2026-12-26T09:30 UTC (2647 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **304 of 21425** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14724 | 998 | 971 | 4 | 99.70c | $-21.35 | $-0.22 | needs ~3171 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11763 | 174 | 171 | 0 | 99.81c | $+1.48 | $+0.09 | needs ~2483 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14724 | 481 | 470 | 5 | 99.29c | $-17.56 | $-0.37 | needs ~874 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18032 | 3643 | 3600 | 35 | 98.91c | $+3.41 | $+0.01 | needs ~835 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11578 | 1332 | 1305 | 4 | 99.69c | $-13.82 | $-0.11 | needs ~2656 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17706 | 754 | 741 | 5 | 99.26c | $-4.02 | $-0.05 | needs ~744 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7095 | 7057 | 7016 | 510 | 92.71c | $-288.41 | $-0.44 | needs ~811 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14724 | 998 | 941 | 4 | 99.71c | $-144.01 | $-0.15 | needs ~1986 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11763 | 174 | 165 | 0 | 99.82c | $+27.74 | $+0.17 | needs ~1212 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14724 | 481 | 427 | 5 | 99.28c | $-189.83 | $-0.43 | needs ~852 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18032 | 3643 | 3498 | 35 | 98.94c | $+33.54 | $+0.01 | needs ~763 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11578 | 1332 | 1268 | 4 | 99.70c | $-42.29 | $-0.03 | needs ~1543 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17706 | 754 | 723 | 5 | 99.28c | $+1.59 | $+0.00 | needs ~602 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7095 | 7057 | 6957 | 510 | 92.83c | $-3520.27 | $-0.54 | needs ~881 more bets with no loss |

