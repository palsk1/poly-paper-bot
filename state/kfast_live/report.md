# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15143 coin-windows from 2026-11-10T10:30 to 2026-12-13T11:45 UTC (1949 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **214 of 15143** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10579 | 734 | 711 | 3 | 99.67c | $-14.24 | $-0.20 | needs ~2286 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8546 | 130 | 127 | 0 | 99.79c | $+1.33 | $+0.10 | needs ~2067 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10579 | 374 | 364 | 4 | 99.25c | $-13.50 | $-0.37 | needs ~735 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12829 | 2729 | 2698 | 26 | 98.89c | $+11.16 | $+0.04 | needs ~643 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8398 | 973 | 950 | 3 | 99.71c | $-12.62 | $-0.13 | needs ~2684 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12622 | 548 | 538 | 3 | 99.13c | $+10.34 | $+0.19 | needs ~344 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5001 | 4975 | 4942 | 356 | 92.75c | $-191.95 | $-0.42 | needs ~614 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10579 | 734 | 691 | 3 | 99.68c | $-92.26 | $-0.13 | needs ~1519 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8546 | 130 | 124 | 0 | 99.80c | $+22.76 | $+0.18 | needs ~1135 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10579 | 374 | 332 | 4 | 99.24c | $-146.34 | $-0.43 | needs ~715 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12829 | 2729 | 2625 | 26 | 98.92c | $+97.22 | $+0.04 | needs ~607 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8398 | 973 | 925 | 3 | 99.72c | $-56.70 | $-0.06 | needs ~1601 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12622 | 548 | 522 | 3 | 99.15c | $+131.90 | $+0.25 | needs ~273 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5001 | 4975 | 4903 | 356 | 92.89c | $-2451.10 | $-0.53 | needs ~680 more bets with no loss |

