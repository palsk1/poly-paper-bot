# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23900 coin-windows from 2026-11-10T10:30 to 2026-12-30T08:45 UTC (2922 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **351 of 23900** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16330 | 1128 | 1100 | 4 | 99.69c | $-17.40 | $-0.16 | needs ~2768 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12991 | 199 | 196 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2691 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16330 | 538 | 527 | 5 | 99.26c | $-12.38 | $-0.23 | needs ~770 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20033 | 3993 | 3950 | 38 | 98.90c | $+9.73 | $+0.02 | needs ~798 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12788 | 1517 | 1489 | 4 | 99.70c | $-11.50 | $-0.08 | needs ~2662 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19675 | 858 | 844 | 6 | 99.29c | $-10.14 | $-0.12 | needs ~929 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7947 | 7903 | 7859 | 579 | 92.76c | $-442.06 | $-0.60 | needs ~1067 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16330 | 1128 | 1067 | 4 | 99.69c | $-95.52 | $-0.09 | needs ~1714 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12991 | 199 | 188 | 0 | 99.82c | $+30.60 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16330 | 538 | 480 | 5 | 99.26c | $-138.42 | $-0.28 | needs ~748 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20033 | 3993 | 3837 | 38 | 98.93c | $+103.55 | $+0.03 | needs ~711 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12788 | 1517 | 1450 | 4 | 99.71c | $-4.60 | $-0.00 | needs ~1454 more bets with no loss |
| Buy now, 30 s left (z 4+) | 19675 | 858 | 825 | 6 | 99.31c | $-52.24 | $-0.06 | needs ~749 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7947 | 7903 | 7791 | 579 | 92.88c | $-5094.22 | $-0.70 | needs ~1141 more bets with no loss |

