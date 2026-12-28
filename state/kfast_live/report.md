# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22694 coin-windows from 2026-11-10T10:30 to 2026-12-28T09:00 UTC (2788 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **329 of 22694** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15554 | 1087 | 1059 | 4 | 99.69c | $-18.07 | $-0.17 | needs ~2779 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12394 | 193 | 190 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2608 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15554 | 520 | 509 | 5 | 99.25c | $-13.44 | $-0.26 | needs ~781 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19064 | 3846 | 3803 | 36 | 98.91c | $+12.26 | $+0.03 | needs ~757 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12206 | 1465 | 1437 | 4 | 99.70c | $-11.80 | $-0.08 | needs ~2612 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18714 | 816 | 803 | 5 | 99.28c | $-1.56 | $-0.02 | needs ~725 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7543 | 7502 | 7459 | 547 | 92.76c | $-394.57 | $-0.57 | needs ~986 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15554 | 1087 | 1029 | 4 | 99.69c | $-104.97 | $-0.10 | needs ~1740 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12394 | 193 | 184 | 0 | 99.82c | $+30.17 | $+0.16 | needs ~1227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15554 | 520 | 465 | 5 | 99.25c | $-148.44 | $-0.31 | needs ~759 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19064 | 3846 | 3694 | 36 | 98.94c | $+126.42 | $+0.03 | needs ~677 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12206 | 1465 | 1400 | 4 | 99.70c | $-11.86 | $-0.01 | needs ~1456 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18714 | 816 | 785 | 5 | 99.30c | $+30.53 | $+0.04 | needs ~574 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7543 | 7502 | 7396 | 547 | 92.89c | $-4600.85 | $-0.66 | needs ~1060 more bets with no loss |

