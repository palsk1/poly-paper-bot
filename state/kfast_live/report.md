# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 10607 coin-windows from 2026-11-10T10:30 to 2026-12-02T12:15 UTC (1445 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **174 of 10607** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7446 | 584 | 567 | 2 | 99.65c | $-6.07 | $-0.11 | needs ~1588 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6065 | 103 | 101 | 0 | 99.79c | $+1.06 | $+0.10 | needs ~2095 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7446 | 301 | 291 | 3 | 99.21c | $-7.85 | $-0.27 | needs ~588 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9027 | 2059 | 2038 | 24 | 98.84c | $-26.16 | $-0.13 | needs ~955 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5972 | 764 | 747 | 3 | 99.70c | $-15.51 | $-0.21 | needs ~2685 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8872 | 434 | 426 | 3 | 99.04c | $+5.65 | $+0.13 | needs ~364 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3584 | 3562 | 3541 | 246 | 92.88c | $-92.35 | $-0.28 | needs ~428 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 7446 | 584 | 552 | 2 | 99.65c | $-21.12 | $-0.04 | needs ~1081 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 6065 | 103 | 98 | 0 | 99.80c | $+17.99 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 7446 | 301 | 265 | 3 | 99.21c | $-87.71 | $-0.32 | needs ~567 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 9027 | 2059 | 1991 | 24 | 98.87c | $-272.40 | $-0.14 | needs ~929 more bets with no loss |
| Buy now, 60 s left (z 4+) | 5972 | 764 | 731 | 3 | 99.71c | $-100.73 | $-0.14 | needs ~1709 more bets with no loss |
| Buy now, 30 s left (z 4+) | 8872 | 434 | 415 | 3 | 99.06c | $+79.35 | $+0.19 | needs ~308 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 3584 | 3562 | 3513 | 246 | 93.02c | $-1275.32 | $-0.39 | needs ~474 more bets with no loss |

