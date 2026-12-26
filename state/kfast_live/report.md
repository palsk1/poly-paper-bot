# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 21407 coin-windows from 2026-11-10T10:30 to 2026-12-26T10:45 UTC (2645 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **304 of 21407** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14716 | 997 | 970 | 4 | 99.70c | $-20.79 | $-0.21 | needs ~3047 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11757 | 173 | 170 | 0 | 99.81c | $+1.46 | $+0.09 | needs ~2505 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14716 | 481 | 470 | 5 | 99.27c | $-17.03 | $-0.36 | needs ~852 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18015 | 3638 | 3595 | 35 | 98.91c | $+3.65 | $+0.01 | needs ~831 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11576 | 1329 | 1302 | 4 | 99.69c | $-13.77 | $-0.11 | needs ~2643 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17689 | 753 | 740 | 5 | 99.25c | $-3.44 | $-0.05 | needs ~725 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7089 | 7051 | 7010 | 510 | 92.70c | $-287.87 | $-0.44 | needs ~809 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14716 | 997 | 940 | 4 | 99.70c | $-138.55 | $-0.15 | needs ~1921 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11757 | 173 | 164 | 0 | 99.82c | $+27.47 | $+0.17 | needs ~1219 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14716 | 481 | 430 | 5 | 99.27c | $-183.59 | $-0.41 | needs ~831 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18015 | 3638 | 3493 | 35 | 98.94c | $+35.75 | $+0.01 | needs ~759 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11576 | 1329 | 1265 | 4 | 99.70c | $-42.04 | $-0.03 | needs ~1537 more bets with no loss |
| Buy now, 30 s left (z 4+) | 17689 | 753 | 722 | 5 | 99.27c | $+7.18 | $+0.01 | needs ~586 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7089 | 7051 | 6951 | 510 | 92.83c | $-3514.67 | $-0.54 | needs ~879 more bets with no loss |

