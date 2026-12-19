# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17672 coin-windows from 2026-11-10T10:30 to 2026-12-19T17:15 UTC (2230 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **255 of 17672** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12245 | 810 | 786 | 4 | 99.68c | $-23.13 | $-0.29 | needs ~2922 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9850 | 145 | 142 | 0 | 99.77c | $+1.75 | $+0.12 | needs ~1722 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12245 | 411 | 401 | 5 | 99.25c | $-21.13 | $-0.53 | needs ~889 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14910 | 3072 | 3036 | 31 | 98.88c | $-3.68 | $-0.01 | needs ~843 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9674 | 1084 | 1059 | 3 | 99.71c | $-11.07 | $-0.10 | needs ~2657 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14663 | 613 | 601 | 4 | 99.14c | $+4.61 | $+0.08 | needs ~467 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5819 | 5787 | 5750 | 425 | 92.60c | $-245.12 | $-0.46 | needs ~704 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12245 | 810 | 758 | 4 | 99.68c | $-175.77 | $-0.23 | needs ~1939 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9850 | 145 | 136 | 0 | 99.78c | $+28.03 | $+0.20 | needs ~990 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12245 | 411 | 366 | 5 | 99.25c | $-223.46 | $-0.59 | needs ~866 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14910 | 3072 | 2949 | 31 | 98.91c | $-49.55 | $-0.02 | needs ~794 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9674 | 1084 | 1021 | 3 | 99.72c | $-33.78 | $-0.03 | needs ~1526 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14663 | 613 | 584 | 4 | 99.16c | $+76.68 | $+0.13 | needs ~382 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5819 | 5787 | 5694 | 425 | 92.73c | $-3065.60 | $-0.58 | needs ~771 more bets with no loss |

