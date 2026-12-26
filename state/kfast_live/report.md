# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21407 coin-windows from 2026-11-10T10:30 to 2026-12-26T09:00 UTC (2645 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **304 of 21407** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14712 | 996 | 969 | 4 | 99.70c | $-21.37 | $-0.22 | needs ~3169 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11755 | 174 | 171 | 0 | 99.81c | $+1.48 | $+0.09 | needs ~2483 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14712 | 479 | 468 | 5 | 99.28c | $-17.66 | $-0.38 | needs ~874 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18015 | 3638 | 3595 | 35 | 98.91c | $+3.33 | $+0.01 | needs ~835 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11570 | 1329 | 1302 | 4 | 99.69c | $-13.84 | $-0.11 | needs ~2653 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17689 | 752 | 739 | 5 | 99.26c | $-4.02 | $-0.05 | needs ~742 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7090 | 7052 | 7011 | 510 | 92.70c | $-288.47 | $-0.44 | needs ~810 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14712 | 996 | 939 | 4 | 99.71c | $-144.37 | $-0.15 | needs ~1986 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11755 | 174 | 165 | 0 | 99.82c | $+27.74 | $+0.17 | needs ~1212 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14712 | 479 | 427 | 5 | 99.28c | $-190.23 | $-0.43 | needs ~854 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18015 | 3638 | 3493 | 35 | 98.94c | $+32.52 | $+0.01 | needs ~763 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11570 | 1329 | 1265 | 4 | 99.70c | $-42.68 | $-0.03 | needs ~1542 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17689 | 752 | 721 | 5 | 99.28c | $+1.41 | $+0.00 | needs ~600 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7090 | 7052 | 6952 | 510 | 92.83c | $-3521.19 | $-0.54 | needs ~881 more bets with no loss |

