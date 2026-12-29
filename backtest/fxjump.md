# kc_maker_jump's cushion on currencies, gold and silver (29 Dec 2026)

Jan's ask: a card for fx and metals that works like `kc_maker_jump`. Paper only, the live fx bot is unchanged.

**Rule picked before the fresh days were read (committed 29 Dec):** `kc_maker_fxmetal_core`'s bid, bar 2.3 kept, a usual
move = the larger of the last 10 minutes' and the last hour's. No card: `kc_maker_fx_hold` (`backtest/fxhold.md`) did better the same day and took its place.
Data when it was picked: currency pairs to 18 Dec, gold and silver to 27 Nov.

- **Copying the crypto card straight is worse.** With its lower bar (1.8) old rounds made +$234 against +$453 for today's fx rule.
- **With the fx bar kept it is the same money with fewer hits:** +$435, 35 lost bids instead of 62. The bids it skips were
  worth almost nothing: 956 bids, 27 of them lost, +$19 together.
- **Don't expect more money.** The difference a day against today's rule is about zero (luck range -$1.39 to +$0.90).
- Found by looking at 16 versions. A usual move that also counts the last 4 hours, bar 2.0, looked about as good.

Limits: the replay looks once a minute, the live loop every 15 seconds. Fills come from real trade lists, but only as if
we were first in line at our price.

Tool: `fxjump.py`.

<!-- tables -->

### How far the history reaches

- EUR/USD: 24 Sep to 29 Dec
- GBP/USD: 24 Sep to 29 Dec
- USD/JPY: 24 Sep to 29 Dec
- USD/CAD: 08 Oct to 29 Dec
- AUD/USD: 08 Oct to 29 Dec
- Gold: 01 Oct to 27 Nov
- Silver: 01 Oct to 27 Nov

### Bought bids / lost, P&L at $10 bids

| A usual move is the larger of | to 31 Oct | Nov | 1-10 Dec | from 11 Dec | All | Pairs | Gold + silver | Worst day |
|---|---|---|---|---|---|---|---|---|
| today's rule (last hour, bar 2.3) | 2879 / 19, +$320.15 | 2565 / 31, +$85.61 | 696 / 4, +$76.70 | 651 / 17, -$58.53 | 6791 / 71, +$423.94 | 4703 / 61, +$251.66 | 2088 / 10, +$172.28 | -$24.13 |
| last hour only, bar 1.8 | 4017 / 68, +$247.31 | 3718 / 98, -$153.71 | 1091 / 18, +$68.54 | 1260 / 44, -$142.20 | 10086 / 228, +$19.94 | 7280 / 192, -$193.63 | 2806 / 36, +$213.57 | -$81.09 |
| last hour only, bar 2.0 | 3562 / 45, +$292.60 | 3182 / 59, +$23.34 | 941 / 9, +$102.54 | 1001 / 31, -$103.75 | 8686 / 144, +$314.73 | 6158 / 123, +$87.86 | 2528 / 21, +$226.87 | -$38.45 |
| last hour only, bar 2.6 | 2315 / 14, +$213.47 | 2039 / 14, +$116.85 | 483 / 3, +$38.10 | 413 / 8, -$17.54 | 5250 / 39, +$350.88 | 3554 / 33, +$237.25 | 1696 / 6, +$113.63 | -$19.65 |
| 1 h or 10 min, bar 1.6 | 4246 / 78, +$235.15 | 3947 / 112, -$201.70 | 1167 / 24, +$37.27 | 1361 / 49, -$154.57 | 10721 / 263, -$83.85 | 7760 / 223, -$320.64 | 2961 / 40, +$236.79 | -$74.28 |
| 1 h or 10 min, bar 1.8 | 3735 / 48, +$314.89 | 3387 / 76, -$81.95 | 1010 / 13, +$83.18 | 1092 / 40, -$165.93 | 9224 / 177, +$150.18 | 6610 / 151, -$50.60 | 2614 / 26, +$200.78 | -$57.20 |
| 1 h or 10 min, bar 2.0 | 3228 / 29, +$315.11 | 2838 / 40, +$74.51 | 828 / 7, +$81.42 | 817 / 26, -$108.47 | 7711 / 102, +$362.57 | 5397 / 86, +$193.42 | 2314 / 16, +$169.15 | -$36.39 |
| 1 h or 10 min, bar 2.3 | 2503 / 9, +$295.58 | 2233 / 19, +$94.71 | 539 / 3, +$51.43 | 475 / 10, -$27.02 | 5750 / 41, +$414.70 | 3885 / 34, +$296.25 | 1865 / 7, +$118.45 | -$19.55 |
| 1 h or 4 h, bar 1.6 | 3812 / 71, +$158.21 | 3534 / 86, -$85.72 | 986 / 15, +$71.91 | 1172 / 40, -$119.25 | 9504 / 212, +$25.15 | 6841 / 186, -$244.10 | 2663 / 26, +$269.25 | -$54.47 |
| 1 h or 4 h, bar 1.8 | 3324 / 39, +$291.15 | 2997 / 53, +$38.06 | 844 / 9, +$82.89 | 916 / 26, -$69.03 | 8081 / 127, +$343.07 | 5756 / 110, +$125.39 | 2325 / 17, +$217.68 | -$42.33 |
| 1 h or 4 h, bar 2.0 | 2855 / 27, +$250.70 | 2525 / 28, +$134.46 | 702 / 5, +$80.34 | 690 / 14, -$14.97 | 6772 / 74, +$450.53 | 4740 / 66, +$247.49 | 2032 / 8, +$203.04 | -$29.77 |
| 1 h or 4 h, bar 2.3 | 2203 / 11, +$235.05 | 1939 / 14, +$119.11 | 487 / 3, +$44.33 | 427 / 5, +$14.67 | 5056 / 33, +$413.16 | 3473 / 29, +$282.17 | 1583 / 4, +$130.99 | -$16.78 |
| 1 h, 10 min or 4 h, bar 1.6 | 3647 / 54, +$248.11 | 3355 / 77, -$82.61 | 954 / 15, +$55.11 | 1082 / 36, -$118.85 | 9038 / 182, +$101.76 | 6471 / 160, -$146.05 | 2567 / 22, +$247.81 | -$48.04 |
| 1 h, 10 min or 4 h, bar 1.8 | 3124 / 25, +$340.62 | 2769 / 37, +$101.24 | 786 / 7, +$78.75 | 807 / 22, -$69.04 | 7486 / 91, +$451.57 | 5288 / 79, +$255.55 | 2198 / 12, +$196.02 | -$37.00 |
| 1 h, 10 min or 4 h, bar 2.0 | 2614 / 16, +$271.08 | 2303 / 19, +$141.33 | 617 / 3, +$72.09 | 570 / 10, -$7.65 | 6104 / 48, +$476.84 | 4219 / 43, +$308.27 | 1885 / 5, +$168.57 | -$33.33 |
| 1 h, 10 min or 4 h, bar 2.3 | 1951 / 4, +$228.83 | 1749 / 9, +$106.20 | 382 / 2, +$32.29 | 311 / 1, +$32.38 | 4393 / 16, +$399.70 | 2953 / 14, +$298.66 | 1440 / 2, +$101.04 | -$20.99 |

### Fresh days only (pairs from 19 Dec, gold and silver from 28 Nov)

| Rule | Pairs | Gold + silver | Together |
|---|---|---|---|
| today's rule (last hour, bar 2.3) | 325 / 9, -$31.08 | 0 / 0, +$0.00 | 325 / 9, -$31.08 |
| 1 h or 10 min, bar 2.3 | 243 / 6, -$20.58 | 0 / 0, +$0.00 | 243 / 6, -$20.58 |
| 1 h or 10 min, bar 1.8 | 522 / 20, -$84.69 | 0 / 0, +$0.00 | 522 / 20, -$84.69 |

### Difference a day against today's rule (82 days, whole days re-drawn 4,000 times)

- last hour only, bar 1.8: -$4.93, luck range -$7.25 to -$2.77
- last hour only, bar 2.0: -$1.35, luck range -$2.91 to +$0.15
- last hour only, bar 2.6: -$0.90, luck range -$2.08 to +$0.29
- 1 h or 10 min, bar 1.6: -$6.19, luck range -$8.89 to -$3.51
- 1 h or 10 min, bar 1.8: -$3.34, luck range -$5.44 to -$1.38
- 1 h or 10 min, bar 2.0: -$0.76, luck range -$2.29 to +$0.77
- 1 h or 10 min, bar 2.3: -$0.11, luck range -$1.14 to +$0.99
- 1 h or 4 h, bar 1.6: -$4.86, luck range -$7.68 to -$2.21
- 1 h or 4 h, bar 1.8: -$0.99, luck range -$2.82 to +$0.78
- 1 h or 4 h, bar 2.0: +$0.32, luck range -$1.25 to +$1.93
- 1 h or 4 h, bar 2.3: -$0.13, luck range -$1.51 to +$1.30
- 1 h, 10 min or 4 h, bar 1.6: -$3.93, luck range -$6.55 to -$1.32
- 1 h, 10 min or 4 h, bar 1.8: +$0.34, luck range -$1.47 to +$2.08
- 1 h, 10 min or 4 h, bar 2.0: +$0.65, luck range -$1.05 to +$2.46
- 1 h, 10 min or 4 h, bar 2.3: -$0.30, luck range -$1.79 to +$1.34
