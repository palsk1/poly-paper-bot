# Which safety bar for the real Kalshi bid? (9 Dec 2026)

Jan: "as soon as we go to 9 shares we lose with livebot", then "try it with lower cushion and 10m windows and 90 cents lowest too" and "calculate in won and pulled bids". Research only, real bot unchanged. Code `kbar.py`.

## The short answer

- **9 shares is not the problem.** The bot bids about $8.90; shares = dollars / price, so 9 shares only happens when the price is under 99c. The real bot's 98-99c bids: 318 before 6 Dec, 0 lost, +$22; since 6 Dec 68, 4 lost, -$27; all 386 about even. 9-share bids get bought as often as 8-share ones (69 vs 66 of 100 shares), and losing bids are bought whole at any size. Paper kc_maker / _safe / _safe_usd are all ahead at 98-99c over 4 weeks. A bad patch, not the size.
- **Raising the bar costs money.** Over 143 days, at $10 bids, counting only as many bought bids as the real bot really gets: today's 2.3 bar +$4.11 a day, 2.5 +$3.91, 2.7 +$3.33, 3.0 +$2.65. 2.5 made less than 2.3 in every month, July to December. Fewer losses, but the lost wins cost more.
- **Lowering the bar stopped working.** 1.5 and 2.0 made the most in July-October, then fell apart: 1.5 lost money in November-December (-$0.92 a day at real fill), 2.0 lost in December. The paper cards agree (kc_maker_mid 1.5: +$0.52 a day since 26 Nov, 19 lost; kc_maker_mid_10m_fast: -$26 in 2 days, 15 lost).
- **The best version: 10 minutes out, 90c+, keep the 2.3 bar.** +$6.08 a day against +$4.11 (real fill), ahead of today's rule in every month, +$3.47 against +$2.17 in November-December. Paper twin kc_maker_safe_usd_10m since 25 Nov: +$3.84 a day, 0 lost, against +$3.06 for today's rule's paper twin. Caveat: on the check week the replay was about $10 kinder than paper for this rule (+$35 vs +$26), and the real bot looks every 15 s, which catches more flips than a once-a-minute replay (`backtest/kfirst.md`).
- Ceiling (rough guess): at $10 bids about $3.50-6 a day for the 10-minute rule; account needs about 7 times the bid; bad day about -$25.
- **Every bar has been earning less since November.** The edge is shrinking in all versions, so keep watching per-day numbers, not only losses.

<!-- tables -->

# Which safety bar for the real Kalshi bid? (9 Dec 2026, `kbar.py`)

Jan: "as soon as we go to 9 shares we lose", then "try it with lower cushion and 10m windows and 90 cents lowest too". Research only, real bot unchanged.

History: 89,099 Kalshi 15-minute crypto windows, 7 coins, 13 Jul to 02 Dec 2026 (143 days), looks at each minute end, $10 bids. 'Real fill' counts every losing bid (they always get bought) and only as many winning bids as the real bot really gets bought (71 in 100). Check against paper on 26 Nov-2 Dec: today's rule replayed +$20.39, paper twin kc_maker_safe_usd +$20.60; the 10-minute rule replayed +$35.28, paper kc_maker_safe_usd_10m +$25.74 (the replay is a bit kind there).

| Rule | Bar | Bids | Bought | Lost | A day (all bought) | A day (real fill) | Nov-2 Dec a day (real fill) | Worst day | Luck range a day |
|---|---|---|---|---|---|---|---|---|---|
| 5 to 1 min left, 95c+ (today) | 1.5 | 25,583 | 22,226 | 254 | +$9.50 | +$4.47 | -$0.92 | -$46.69 | +$7.48 to +$11.59 |
| 5 to 1 min left, 95c+ (today) | 2.0 | 17,004 | 14,388 | 99 | +$6.07 | +$3.97 | +$1.34 | -$37.84 | +$4.63 to +$7.45 |
| 5 to 1 min left, 95c+ (today) | 2.3 | 14,108 | 11,824 | 54 | +$5.54 | +$4.11 | +$2.17 | -$25.38 | +$4.49 to +$6.57 |
| 5 to 1 min left, 95c+ (today) | 2.5 | 12,245 | 10,134 | 33 | +$4.95 | +$3.91 | +$1.55 | -$26.37 | +$4.09 to +$5.80 |
| 5 to 1 min left, 95c+ (today) | 2.7 | 10,545 | 8,582 | 23 | +$4.05 | +$3.33 | +$0.91 | -$27.70 | +$3.28 to +$4.80 |
| 5 to 1 min left, 95c+ (today) | 3.0 | 8,306 | 6,592 | 13 | +$3.07 | +$2.65 | +$0.78 | -$18.46 | +$2.51 to +$3.62 |
| 10 to 1 min left, 90c+ | 1.5 | 28,874 | 25,687 | 555 | +$17.84 | +$6.17 | -$0.06 | -$54.34 | +$14.03 to +$21.67 |
| 10 to 1 min left, 90c+ | 2.0 | 18,333 | 15,857 | 155 | +$10.62 | +$6.75 | +$3.15 | -$33.92 | +$8.85 to +$12.46 |
| 10 to 1 min left, 90c+ | 2.3 | 15,040 | 12,885 | 82 | +$8.53 | +$6.08 | +$3.47 | -$25.52 | +$7.18 to +$9.83 |
| 10 to 1 min left, 90c+ | 2.5 | 13,001 | 11,009 | 54 | +$6.96 | +$5.22 | +$2.52 | -$24.26 | +$5.87 to +$8.03 |
| 10 to 1 min left, 90c+ | 2.7 | 11,102 | 9,241 | 38 | +$5.33 | +$4.16 | +$1.70 | -$26.63 | +$4.39 to +$6.25 |
| 10 to 1 min left, 90c+ | 3.0 | 8,658 | 7,011 | 25 | +$3.52 | +$2.87 | +$1.08 | -$23.84 | +$2.79 to +$4.24 |

**A day by month (all bought, $10 bids)**

| Rule | Bar | 2026-07 | 2026-08 | 2026-09 | 2026-10 | 2026-11 | 2026-12 |
|---|---|---|---|---|---|---|---|
| 5 to 1 min left, 95c+ (today) | 1.5 | +$11.00 | +$12.20 | +$11.34 | +$10.93 | +$3.53 | -$6.64 |
| 5 to 1 min left, 95c+ (today) | 2.0 | +$5.57 | +$7.20 | +$9.18 | +$5.68 | +$3.01 | -$1.15 |
| 5 to 1 min left, 95c+ (today) | 2.3 | +$5.75 | +$6.69 | +$7.45 | +$4.91 | +$3.16 | +$2.39 |
| 5 to 1 min left, 95c+ (today) | 2.5 | +$5.39 | +$5.76 | +$6.90 | +$4.76 | +$2.29 | +$1.55 |
| 5 to 1 min left, 95c+ (today) | 2.7 | +$4.01 | +$5.07 | +$5.50 | +$4.36 | +$1.43 | +$1.25 |
| 5 to 1 min left, 95c+ (today) | 3.0 | +$3.18 | +$3.65 | +$4.67 | +$2.93 | +$1.10 | +$0.77 |
| 10 to 1 min left, 90c+ | 1.5 | +$20.89 | +$19.18 | +$24.89 | +$16.99 | +$10.29 | -$11.13 |
| 10 to 1 min left, 90c+ | 2.0 | +$11.51 | +$11.42 | +$15.94 | +$9.22 | +$6.18 | -$1.62 |
| 10 to 1 min left, 90c+ | 2.3 | +$8.81 | +$8.94 | +$12.50 | +$7.68 | +$5.08 | +$4.85 |
| 10 to 1 min left, 90c+ | 2.5 | +$7.88 | +$7.25 | +$10.26 | +$6.29 | +$3.73 | +$3.28 |
| 10 to 1 min left, 90c+ | 2.7 | +$5.45 | +$6.45 | +$7.49 | +$4.93 | +$2.54 | +$2.54 |
| 10 to 1 min left, 90c+ | 3.0 | +$3.63 | +$4.06 | +$5.51 | +$3.02 | +$1.56 | +$1.41 |
