# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 22586 coin-windows from 2026-11-10T10:30 to 2026-12-28T03:00 UTC (2776 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **327 of 22586** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15474 | 1078 | 1050 | 4 | 99.69c | $-18.30 | $-0.17 | needs ~2796 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12334 | 193 | 190 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2608 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15474 | 516 | 505 | 5 | 99.25c | $-13.71 | $-0.27 | needs ~784 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18964 | 3828 | 3785 | 36 | 98.91c | $+10.83 | $+0.03 | needs ~771 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12148 | 1457 | 1429 | 4 | 99.70c | $-11.88 | $-0.08 | needs ~2608 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18614 | 811 | 798 | 5 | 99.28c | $-1.62 | $-0.02 | needs ~722 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7515 | 7475 | 7433 | 540 | 92.78c | $-354.86 | $-0.51 | needs ~929 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15474 | 1078 | 1020 | 4 | 99.69c | $-107.84 | $-0.10 | needs ~1752 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12334 | 193 | 184 | 0 | 99.82c | $+30.17 | $+0.16 | needs ~1227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15474 | 516 | 461 | 5 | 99.25c | $-151.20 | $-0.32 | needs ~763 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 18964 | 3828 | 3677 | 36 | 98.94c | $+111.65 | $+0.03 | needs ~691 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12148 | 1457 | 1392 | 4 | 99.70c | $-13.24 | $-0.01 | needs ~1458 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18614 | 811 | 780 | 5 | 99.29c | $+29.68 | $+0.04 | needs ~572 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7515 | 7475 | 7371 | 540 | 92.90c | $-4204.59 | $-0.61 | needs ~1002 more bets with no loss |

