# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22811 coin-windows from 2026-11-10T10:30 to 2026-12-28T14:00 UTC (2801 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **329 of 22811** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15629 | 1092 | 1064 | 4 | 99.69c | $-18.05 | $-0.17 | needs ~2788 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12456 | 195 | 192 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2636 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15629 | 521 | 510 | 5 | 99.26c | $-13.39 | $-0.26 | needs ~780 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19159 | 3858 | 3815 | 36 | 98.91c | $+13.26 | $+0.04 | needs ~747 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12263 | 1466 | 1438 | 4 | 99.70c | $-11.77 | $-0.08 | needs ~2609 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18808 | 819 | 806 | 5 | 99.28c | $-1.55 | $-0.02 | needs ~728 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7581 | 7540 | 7497 | 547 | 92.78c | $-378.56 | $-0.54 | needs ~965 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15629 | 1092 | 1034 | 4 | 99.69c | $-104.33 | $-0.10 | needs ~1742 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12456 | 195 | 186 | 0 | 99.82c | $+30.35 | $+0.16 | needs ~1231 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15629 | 521 | 466 | 5 | 99.25c | $-147.94 | $-0.31 | needs ~759 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19159 | 3858 | 3706 | 36 | 98.94c | $+136.77 | $+0.04 | needs ~666 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12263 | 1466 | 1401 | 4 | 99.70c | $-11.50 | $-0.01 | needs ~1455 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18808 | 819 | 788 | 5 | 99.30c | $+30.90 | $+0.04 | needs ~575 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7581 | 7540 | 7435 | 547 | 92.90c | $-4442.73 | $-0.64 | needs ~1039 more bets with no loss |

