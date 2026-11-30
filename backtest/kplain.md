# Plain kc_maker over 4 months: was the good live run luck?

Generated 2026-11-30T13:08:47Z. Code `kdocs.py plain`. Paper only. Jan (30 Nov) said yes to running plain kc_maker over the same 4 months the checked versions were tested on.

82056 windows, closing 2026-07-16 to 2026-11-24, all 7 coins: the same windows and the same bid as `backtest/kprice.md` (one tick in front of the best bid on the leading side, 95c+, filled only from real trades). '$10 a day' = average profit a day with $10 bids.

## In plain words (Claude, 30 Nov)

- **Yes, plain kc_maker's good 3 live weeks were mostly luck.** Over 4 months (16 Jul - 24 Nov, 132 days, $10 bids,
  each window bid at one minute from 1 to 5 like the live track) plain kc_maker made **+$2.29 a day** (+$0.12 per $100,
  404 lost of 25,284). Exam: "Ahead, but could be luck", and its second half only +$0.03 per $100.
- **The checked versions did better:** `kc_maker_safe` (Binance check) **+$3.71 a day**, `kc_maker_safe_usd` (the real
  bot's rule) **+$3.86 a day**. Both rate "Looks real". The real bot's rule loses the least: 45 lost bets in 4 months.
- **Plain is getting worse.** Month by month it made +$146 (Aug), +$121 (Sep), +$12 (Oct), -$40 (1-24 Nov). The real
  bot's rule was ahead every month.
- **Bad days:** plain's worst day was -$69 and it was behind on 54 of 132 days. Binance check: worst -$32, 39 days
  behind. Real bot's rule: worst -$23, 30 days behind.
- **Live paper looks kinder than the replay.** On the same days (14-24 Nov) the replay gives plain about $0-20, the live
  paper track +$86; Binance check +$23 vs +$51; real bot's rule +$4 vs +$40. So the live paper numbers run high for all
  three (how fills are counted, plus luck). Compare tracks with each other, not with the history in dollars.
- No change to any track.

## By minutes left

| Minutes left | Track | Bets | Lost | Per $100 | $10 a day |
|---|---|---|---|---|---|
| 1 | plain kc_maker (no check) | 20130 | 254 | -$0.07 | -$1.16 |
| 1 | kc_maker_safe (Binance) | 9194 | 74 | +$0.09 | +$0.64 |
| 1 | kc_maker_safe_usd (Binance + gap) | 5005 | 16 | +$0.17 | +$0.63 |
| 2 | plain kc_maker (no check) | 31710 | 431 | +$0.01 | +$0.31 |
| 2 | kc_maker_safe (Binance) | 17468 | 134 | +$0.24 | +$3.19 |
| 2 | kc_maker_safe_usd (Binance + gap) | 12638 | 46 | +$0.29 | +$2.83 |
| 3 | plain kc_maker (no check) | 30202 | 445 | +$0.19 | +$4.37 |
| 3 | kc_maker_safe (Binance) | 16912 | 129 | +$0.48 | +$6.17 |
| 3 | kc_maker_safe_usd (Binance + gap) | 12684 | 48 | +$0.51 | +$4.99 |
| 4 | plain kc_maker (no check) | 25058 | 387 | +$0.52 | +$9.90 |
| 4 | kc_maker_safe (Binance) | 13774 | 144 | +$0.58 | +$6.10 |
| 4 | kc_maker_safe_usd (Binance + gap) | 10304 | 63 | +$0.67 | +$5.26 |
| 5 | plain kc_maker (no check) | 19039 | 380 | +$0.43 | +$6.27 |
| 5 | kc_maker_safe (Binance) | 10215 | 139 | +$0.66 | +$5.13 |
| 5 | kc_maker_safe_usd (Binance + gap) | 7394 | 71 | +$0.73 | +$4.12 |

## Live-like mix (each window gets one minute from 1 to 5)

| Track | Bets | Lost | Per $100 | $10 a day |
|---|---|---|---|---|
| plain kc_maker (no check) | 25284 | 404 | +$0.12 | +$2.29 |
| kc_maker_safe (Binance) | 13556 | 132 | +$0.36 | +$3.71 |
| kc_maker_safe_usd (Binance + gap) | 9649 | 45 | +$0.52 | +$3.86 |

## By month (live-like mix, $10 bets, profit in the month / lost bets)

| Month | plain kc_maker (no check) | kc_maker_safe (Binance) | kc_maker_safe_usd (Binance + gap) |
|---|---|---|---|
| 2026-07 | +$60.35 (2616 bets, 38 lost, +$0.23 per $100) | +$47.90 (1349 bets, 15 lost, +$0.36 per $100) | +$31.98 (834 bets, 5 lost, +$0.38 per $100) |
| 2026-08 | +$145.97 (5501 bets, 84 lost, +$0.26 per $100) | +$131.68 (2950 bets, 29 lost, +$0.44 per $100) | +$170.69 (2152 bets, 7 lost, +$0.79 per $100) |
| 2026-09 | +$121.37 (6044 bets, 96 lost, +$0.20 per $100) | +$125.21 (3470 bets, 31 lost, +$0.36 per $100) | +$170.99 (3026 bets, 17 lost, +$0.56 per $100) |
| 2026-10 | +$12.01 (6703 bets, 108 lost, +$0.02 per $100) | +$152.90 (3543 bets, 31 lost, +$0.43 per $100) | +$71.87 (2245 bets, 12 lost, +$0.32 per $100) |
| 2026-11 | -$39.56 (4420 bets, 78 lost, -$0.09 per $100) | +$28.86 (2244 bets, 26 lost, +$0.13 per $100) | +$60.24 (1392 bets, 4 lost, +$0.43 per $100) |

## By 2-week block (live-like mix, profit at $10 bets)

| Block starting | plain kc_maker (no check) | kc_maker_safe (Binance) | kc_maker_safe_usd (Binance + gap) |
|---|---|---|---|
| 2026-07-02 | +$0.06 | +$0.00 | +$0.00 |
| 2026-07-16 | +$46.98 | +$42.57 | +$36.19 |
| 2026-07-30 | -$35.51 | +$14.34 | +$43.43 |
| 2026-08-13 | +$99.71 | +$71.98 | +$78.72 |
| 2026-08-27 | +$75.56 | +$75.92 | +$84.45 |
| 2026-09-10 | +$80.24 | +$76.72 | +$106.81 |
| 2026-09-24 | +$7.46 | +$48.47 | +$47.91 |
| 2026-10-08 | +$45.83 | +$82.29 | +$27.54 |
| 2026-10-22 | -$14.36 | +$54.71 | +$32.83 |
| 2026-11-05 | +$29.79 | +$9.26 | +$28.46 |
| 2026-11-19 | -$35.62 | +$10.28 | +$19.42 |

Blocks ahead: plain kc_maker (no check) 8 of 11, kc_maker_safe (Binance) 10 of 11, kc_maker_safe_usd (Binance + gap) 10 of 11

## Worst days (live-like mix, $10 bets)

- plain kc_maker (no check): 2026-10-05 -$69.27, 2026-09-15 -$57.59, 2026-10-12 -$57.53; days behind 54 of 132
- kc_maker_safe (Binance): 2026-09-08 -$31.70, 2026-07-27 -$30.14, 2026-08-14 -$22.61; days behind 39 of 132
- kc_maker_safe_usd (Binance + gap): 2026-09-08 -$22.55, 2026-09-10 -$10.64, 2026-09-28 -$9.91; days behind 30 of 132

## Exam (live-like mix, $10 bets)

- plain kc_maker (no check): {"id": "plain_kc_maker_no_check_126_day_re_test_live_like_mix", "name": "plain kc_maker (no check), 126-day re-test, live-like mix", "bets": 25284, "tries": 3, "luck_tries": 343, "src": "kdocs.py plain", "note": "30 Nov, Jan: was plain kc_maker's good 3 live weeks luck? Same windows as kprice.md.", "groups": 25284, "events": 25284, "days": 132, "bunched": false, "staked": 248502.53, "profit": 297.47, "per100": 0.12, "lo100": -0.01, "hi100": 0.25, "floor100": -0.16, "no_loss": false, "half1": 0.21, "half2": 0.03, "luck_show": 0.27, "need": 142436, "more": 117152, "pace": 193.02, "eta": "2028-07-23", "in_time": false, "stress": {}, "chart_gap_c": null, "key": "maybe", "verdict": "Ahead, but co
- kc_maker_safe (Binance): {"id": "kc_maker_safe_binance_126_day_re_test_live_like_mix", "name": "kc_maker_safe (Binance), 126-day re-test, live-like mix", "bets": 13556, "tries": 3, "luck_tries": 344, "src": "kdocs.py plain", "note": "30 Nov, Jan: was plain kc_maker's good 3 live weeks luck? Same windows as kprice.md.", "groups": 13556, "events": 13556, "days": 132, "bunched": false, "staked": 133761.27, "profit": 478.73, "per100": 0.36, "lo100": 0.22, "hi100": 0.5, "floor100": 0.06, "no_loss": false, "half1": 0.39, "half2": 0.33, "luck_show": 0.29, "need": 9507, "more": 0, "pace": 103.51, "eta": "2026-11-24", "in_time": true, "stress": {}, "chart_gap_c": null, "key": "good", "verdict": "Looks real"}
- kc_maker_safe_usd (Binance + gap): {"id": "kc_maker_safe_usd_binance_gap_126_day_re_test_live_like_mix", "name": "kc_maker_safe_usd (Binance + gap), 126-day re-test, live-like mix", "bets": 9649, "tries": 3, "luck_tries": 345, "src": "kdocs.py plain", "note": "30 Nov, Jan: was plain kc_maker's good 3 live weeks luck? Same windows as kprice.md.", "groups": 9649, "events": 9649, "days": 132, "bunched": false, "staked": 95542.17, "profit": 497.83, "per100": 0.52, "lo100": 0.41, "hi100": 0.64, "floor100": 0.27, "no_loss": false, "half1": 0.67, "half2": 0.38, "luck_show": 0.24, "need": 2192, "more": 0, "pace": 73.69, "eta": "2026-11-24", "in_time": true, "stress": {}, "chart_gap_c": null, "key": "good", "verdict": "Looks real"}

