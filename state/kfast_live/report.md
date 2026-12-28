# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22964 coin-windows from 2026-11-10T10:30 to 2026-12-28T22:30 UTC (2818 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **334 of 22964** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15727 | 1094 | 1066 | 4 | 99.69c | $-18.05 | $-0.17 | needs ~2794 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12538 | 196 | 193 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2649 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15727 | 521 | 510 | 5 | 99.26c | $-13.39 | $-0.26 | needs ~780 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19285 | 3876 | 3833 | 37 | 98.91c | $+6.05 | $+0.02 | needs ~830 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12342 | 1476 | 1448 | 4 | 99.70c | $-11.73 | $-0.08 | needs ~2622 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18931 | 825 | 812 | 5 | 99.29c | $-1.50 | $-0.02 | needs ~732 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7630 | 7589 | 7546 | 552 | 92.78c | $-397.76 | $-0.57 | needs ~996 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15727 | 1094 | 1035 | 4 | 99.69c | $-104.20 | $-0.10 | needs ~1743 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12538 | 196 | 186 | 0 | 99.82c | $+30.40 | $+0.16 | needs ~1233 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15727 | 521 | 466 | 5 | 99.25c | $-147.94 | $-0.31 | needs ~759 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19285 | 3876 | 3723 | 37 | 98.94c | $+64.82 | $+0.02 | needs ~746 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12342 | 1476 | 1411 | 4 | 99.70c | $-10.30 | $-0.01 | needs ~1456 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18931 | 825 | 794 | 5 | 99.30c | $+31.84 | $+0.04 | needs ~577 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7630 | 7589 | 7483 | 552 | 92.90c | $-4636.89 | $-0.66 | needs ~1070 more bets with no loss |

