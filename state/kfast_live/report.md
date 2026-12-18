# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17123 coin-windows from 2026-11-10T10:30 to 2026-12-18T18:00 UTC (2169 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **244 of 17123** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11897 | 783 | 759 | 4 | 99.68c | $-23.77 | $-0.31 | needs ~2963 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9588 | 137 | 134 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2163 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11897 | 393 | 383 | 5 | 99.25c | $-22.41 | $-0.58 | needs ~907 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14466 | 2986 | 2952 | 30 | 98.88c | $-0.25 | $-0.00 | needs ~794 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9423 | 1048 | 1024 | 3 | 99.71c | $-11.69 | $-0.11 | needs ~2694 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14220 | 596 | 584 | 4 | 99.12c | $+4.23 | $+0.07 | needs ~463 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5636 | 5606 | 5569 | 406 | 92.65c | $-208.03 | $-0.40 | needs ~647 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 11897 | 783 | 736 | 4 | 99.69c | $-183.92 | $-0.25 | needs ~1980 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9588 | 137 | 130 | 0 | 99.80c | $+23.39 | $+0.18 | needs ~1153 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 11897 | 393 | 348 | 5 | 99.25c | $-236.28 | $-0.66 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14466 | 2986 | 2867 | 30 | 98.91c | $-15.82 | $-0.01 | needs ~747 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9423 | 1048 | 991 | 3 | 99.72c | $-42.01 | $-0.04 | needs ~1560 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14220 | 596 | 567 | 4 | 99.14c | $+71.77 | $+0.13 | needs ~381 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5636 | 5606 | 5520 | 406 | 92.78c | $-2682.04 | $-0.52 | needs ~717 more bets with no loss |

