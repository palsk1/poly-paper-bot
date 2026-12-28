# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22829 coin-windows from 2026-11-10T10:30 to 2026-12-28T14:30 UTC (2803 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **330 of 22829** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15641 | 1092 | 1064 | 4 | 99.69c | $-18.05 | $-0.17 | needs ~2788 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12466 | 195 | 192 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2636 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15641 | 521 | 510 | 5 | 99.26c | $-13.39 | $-0.26 | needs ~780 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19171 | 3859 | 3816 | 36 | 98.91c | $+13.28 | $+0.04 | needs ~747 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12272 | 1466 | 1438 | 4 | 99.70c | $-11.77 | $-0.08 | needs ~2609 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18821 | 820 | 807 | 5 | 99.28c | $-1.55 | $-0.02 | needs ~729 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7587 | 7546 | 7503 | 547 | 92.78c | $-374.86 | $-0.54 | needs ~959 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15641 | 1092 | 1034 | 4 | 99.69c | $-104.33 | $-0.10 | needs ~1742 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12466 | 195 | 186 | 0 | 99.82c | $+30.35 | $+0.16 | needs ~1231 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15641 | 521 | 466 | 5 | 99.25c | $-147.94 | $-0.31 | needs ~759 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19171 | 3859 | 3706 | 36 | 98.94c | $+136.81 | $+0.04 | needs ~665 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12272 | 1466 | 1401 | 4 | 99.70c | $-11.50 | $-0.01 | needs ~1455 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18821 | 820 | 789 | 5 | 99.30c | $+30.99 | $+0.04 | needs ~576 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7587 | 7546 | 7441 | 547 | 92.90c | $-4405.98 | $-0.63 | needs ~1033 more bets with no loss |

