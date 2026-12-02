# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10697 coin-windows from 2026-11-10T10:30 to 2026-12-02T14:45 UTC (1455 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **176 of 10697** windows. Reading the Kalshi book takes about 142 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7491 | 588 | 571 | 2 | 99.64c | $-5.72 | $-0.10 | needs ~1545 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6098 | 104 | 102 | 0 | 99.79c | $+1.06 | $+0.10 | needs ~2116 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7491 | 303 | 293 | 3 | 99.20c | $-7.48 | $-0.25 | needs ~578 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9092 | 2074 | 2053 | 24 | 98.84c | $-25.37 | $-0.12 | needs ~951 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6006 | 767 | 750 | 3 | 99.70c | $-15.34 | $-0.20 | needs ~2655 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8935 | 439 | 431 | 3 | 99.01c | $+7.53 | $+0.18 | needs ~328 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3626 | 3604 | 3583 | 254 | 92.88c | $-143.39 | $-0.43 | needs ~509 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7491 | 588 | 556 | 2 | 99.65c | $-17.55 | $-0.03 | needs ~1056 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6098 | 104 | 99 | 0 | 99.80c | $+18.08 | $+0.18 | needs ~1170 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7491 | 303 | 267 | 3 | 99.20c | $-84.19 | $-0.30 | needs ~557 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9092 | 2074 | 2004 | 24 | 98.88c | $-264.72 | $-0.13 | needs ~923 more bets with no loss |
| Buy now, 60 s left (z 4+) | 6006 | 767 | 734 | 3 | 99.70c | $-98.85 | $-0.13 | needs ~1693 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8935 | 439 | 420 | 3 | 99.03c | $+96.29 | $+0.23 | needs ~280 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3626 | 3604 | 3554 | 254 | 93.02c | $-1792.30 | $-0.54 | needs ~556 more bets with no loss |

