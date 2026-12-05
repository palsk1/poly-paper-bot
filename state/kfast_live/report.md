# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 11669 coin-windows from 2026-11-10T10:30 to 2026-12-05T10:00 UTC (1563 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **177 of 11669** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8212 | 612 | 593 | 2 | 99.65c | $-5.69 | $-0.10 | needs ~1599 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6666 | 105 | 103 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2137 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8212 | 316 | 306 | 3 | 99.22c | $-6.83 | $-0.22 | needs ~577 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9937 | 2198 | 2175 | 24 | 98.87c | $-18.31 | $-0.08 | needs ~906 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6565 | 811 | 793 | 3 | 99.71c | $-15.18 | $-0.19 | needs ~2768 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9770 | 456 | 447 | 3 | 99.04c | $+7.57 | $+0.17 | needs ~339 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3878 | 3855 | 3830 | 273 | 92.85c | $-155.55 | $-0.44 | needs ~532 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8212 | 612 | 576 | 2 | 99.66c | $-15.37 | $-0.03 | needs ~1072 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6666 | 105 | 100 | 0 | 99.80c | $+18.17 | $+0.18 | needs ~1175 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8212 | 316 | 280 | 3 | 99.21c | $-77.69 | $-0.27 | needs ~558 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9937 | 2198 | 2124 | 24 | 98.91c | $-195.70 | $-0.09 | needs ~879 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6565 | 811 | 773 | 3 | 99.71c | $-93.70 | $-0.12 | needs ~1722 more bets with no loss |
| Buy now, 30 s left (z 4+) | 9770 | 456 | 434 | 3 | 99.06c | $+98.09 | $+0.22 | needs ~285 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3878 | 3855 | 3799 | 273 | 92.99c | $-1954.16 | $-0.55 | needs ~583 more bets with no loss |

