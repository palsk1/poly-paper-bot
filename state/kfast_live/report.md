# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24539 coin-windows from 2026-11-10T10:30 to 2026-12-31T05:15 UTC (2993 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **361 of 24539** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16761 | 1145 | 1117 | 4 | 99.69c | $-17.33 | $-0.16 | needs ~2799 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13330 | 201 | 198 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2700 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16761 | 551 | 540 | 5 | 99.26c | $-11.73 | $-0.22 | needs ~767 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20577 | 4076 | 4033 | 40 | 98.91c | $-2.90 | $-0.01 | needs ~949 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13111 | 1540 | 1512 | 4 | 99.70c | $-11.38 | $-0.08 | needs ~2687 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20205 | 869 | 855 | 6 | 99.30c | $-10.08 | $-0.12 | needs ~939 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8123 | 8077 | 8033 | 592 | 92.77c | $-460.14 | $-0.61 | needs ~1100 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16761 | 1145 | 1084 | 4 | 99.70c | $-93.49 | $-0.09 | needs ~1723 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13330 | 201 | 190 | 0 | 99.82c | $+30.87 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16761 | 551 | 493 | 5 | 99.26c | $-131.92 | $-0.26 | needs ~745 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20577 | 4076 | 3914 | 40 | 98.93c | $-21.22 | $-0.01 | needs ~853 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13111 | 1540 | 1473 | 4 | 99.71c | $-1.54 | $-0.00 | needs ~1454 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20205 | 869 | 836 | 6 | 99.31c | $-50.72 | $-0.06 | needs ~755 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8123 | 8077 | 7962 | 592 | 92.89c | $-5289.72 | $-0.71 | needs ~1175 more bets with no loss |

