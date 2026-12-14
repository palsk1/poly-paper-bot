# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15215 coin-windows from 2026-11-10T10:30 to 2026-12-14T00:00 UTC (1957 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **216 of 15215** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10629 | 738 | 715 | 3 | 99.67c | $-14.20 | $-0.20 | needs ~2291 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8585 | 130 | 127 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2067 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10629 | 376 | 366 | 4 | 99.25c | $-13.40 | $-0.36 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12890 | 2740 | 2709 | 26 | 98.89c | $+11.40 | $+0.04 | needs ~643 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8438 | 979 | 956 | 3 | 99.71c | $-12.62 | $-0.13 | needs ~2701 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12681 | 551 | 541 | 3 | 99.14c | $+10.36 | $+0.19 | needs ~346 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5027 | 5001 | 4968 | 356 | 92.75c | $-175.85 | $-0.38 | needs ~590 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10629 | 738 | 695 | 3 | 99.68c | $-91.55 | $-0.13 | needs ~1521 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8585 | 130 | 124 | 0 | 99.80c | $+22.76 | $+0.18 | needs ~1135 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10629 | 376 | 334 | 4 | 99.25c | $-145.34 | $-0.42 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12890 | 2740 | 2636 | 26 | 98.92c | $+100.16 | $+0.04 | needs ~606 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8438 | 979 | 931 | 3 | 99.72c | $-56.16 | $-0.06 | needs ~1606 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12681 | 551 | 525 | 3 | 99.15c | $+132.35 | $+0.25 | needs ~274 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5027 | 5001 | 4928 | 356 | 92.90c | $-2292.92 | $-0.50 | needs ~656 more bets with no loss |

