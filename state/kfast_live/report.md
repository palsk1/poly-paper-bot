# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22676 coin-windows from 2026-11-10T10:30 to 2026-12-28T08:30 UTC (2786 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **329 of 22676** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15539 | 1086 | 1058 | 4 | 99.69c | $-18.08 | $-0.17 | needs ~2778 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12381 | 193 | 190 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2608 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15539 | 519 | 508 | 5 | 99.25c | $-13.49 | $-0.27 | needs ~781 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19046 | 3843 | 3800 | 36 | 98.91c | $+12.21 | $+0.03 | needs ~757 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12193 | 1464 | 1436 | 4 | 99.70c | $-11.81 | $-0.08 | needs ~2611 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18696 | 816 | 803 | 5 | 99.28c | $-1.56 | $-0.02 | needs ~725 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7540 | 7499 | 7456 | 547 | 92.76c | $-394.58 | $-0.57 | needs ~986 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15539 | 1086 | 1028 | 4 | 99.69c | $-105.15 | $-0.10 | needs ~1740 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12381 | 193 | 184 | 0 | 99.82c | $+30.17 | $+0.16 | needs ~1227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15539 | 519 | 464 | 5 | 99.25c | $-148.94 | $-0.31 | needs ~759 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19046 | 3843 | 3692 | 36 | 98.94c | $+125.89 | $+0.03 | needs ~677 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12193 | 1464 | 1399 | 4 | 99.70c | $-12.04 | $-0.01 | needs ~1457 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18696 | 816 | 785 | 5 | 99.30c | $+30.53 | $+0.04 | needs ~574 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7540 | 7499 | 7394 | 547 | 92.88c | $-4601.18 | $-0.66 | needs ~1060 more bets with no loss |

