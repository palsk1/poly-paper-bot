# Why the real Kalshi crypto bid went flat after 7 Dec, and what could help (23 Dec 2026)

Jan's ask: the bot went straight up from 22 Nov to 7 Dec and has gone sideways since; he doesn't buy "the market was rough". Find an improvement, use the paper cards too. Research only: no bot or card is changed (Jan, 24 Dec: NEAR and Zcash keep testing on paper, the value is not above the risk). The new cushion runs as paper card `kc_maker_jump` since 24 Dec, first look about 10 Jan. Tool: `kjump.py`.

## What happened

- **The rule didn't change, the losses did.** Real bot, bought bids: 23 Nov-6 Dec 3 lost of 2,152; 7-23 Dec 17 lost of 2,399. The wins pay for about 1 loss in 140, so the second stretch is about $0.
- **The start was better than normal.** Five months of old rounds with the same rule: about 1 lost in 172.
- **But the slump is the worst stretch in the whole five months.** The replay (the plain rule on Kalshi's candles, without anything our server does) also loses on 7-23 Dec. No earlier 17-day stretch made $2 or less; all that did start in December. So it is not a fault in the bot, and "just normal luck" is a weak answer too. Whether it is a rare bad patch or a lead that is fading can't be told yet.
- **The wins have halved.** An average win was 1.1-1.5c per $1 bid in Aug-Sep and is about 0.7c since mid-October. The bot can afford half as many losses as in September.
- **What the December losses share:** a calm hour followed by a jump. The bot measures "a usual move" over the last hour. On 7-23 Dec 9 of the replay's 18 lost bids came when that hour was clearly calmer than the last 4 hours. In the months before, that group was fine, so this alone proves nothing.
- **Paper cards, same days (7-23 Dec):** nearly all the bot's-coins cards are flat or down (kc_maker -$95, kc_maker_safe -$54, kc_maker_mid_fast -$73, kc_maker_safe_usd +$16 at $10 bids). NEAR + Zcash +$14 with 0 lost of 339. Fx and metals +$97 (kc_maker_fxmetal), temperatures +$18.

## What was tried on the rule (about 60 versions)

Higher or lower cushion, both Binance checks, Kalshi's own number, price limits, minutes left, bid 5 ticks lower to 5 higher, one coin dropped, at most 1-5 coins a round, pause after 1-3 lost bids, betting only when the last days went well or badly, hours and weekdays. **None beats today's rule in every period.** A higher bar loses less often and also earns less. The bid price (one step in front) is already the best one. A pause after losses costs a little over time: a loss doesn't make the next one likelier. It stays useful as a brake.

## Two leads

1. **Add NEAR and Zcash (strongest).** Same rule, two more coins. Picked on 27 Nov; the days since then were unseen. Real trade lists: ahead in all three stretches, also on 7-23 Dec when the bot's 7 coins lost. Exam on the unseen days: "Looks real", +$0.41 per $100, 1,094 bought bids, 3 lost. The paper card agrees (0 lost of 534).
   - Ceiling: about +$1 a day at $6 bids, +$4 at $25 (rough guess). Money: 9 bids at once, so $54 at $6. A bad round can now cost up to 9 bids.
2. **A cushion that uses the jumpiest stretch (hunch, paper first).** Usual move = the larger of the last 10 minutes and the last hour, bar 1.8. Ahead of today's rule in all four periods, about +$1.36 a day more at $6 bids. But it was picked from about 60 versions after seeing December, it bids more often on closer calls, and the replay looks once a minute while the bot looks every 15 seconds. The exam says "Looks real", but that is against $0; against today's rule it is only a hunch. Only a paper card can settle it. Ceiling: about +$5 a day at $6 bids, same money as today; worst day about -$30.

Not advised: dropping Bitcoin (about $0 over 90 days, but it earned in Jul-Sep) or HYPE (bad in December, fine before).

## Limits

Fills in the first table come from minute candles, not our place in line, so dollars are too high; compare rows with each other. The coin table uses real trade lists.

<!-- tables -->

### The rule, once a minute, $6 bids (bought bids / lost, dollars a day)

| Rule | 11 Jul-19 Sep | 20 Sep-22 Nov | 23 Nov-6 Dec | 7-23 Dec | All days | Biggest drop |
|---|---|---|---|---|---|---|
| today's rule | 9848 / 68, +$4.73 | 9490 / 42, +$4.27 | 1624 / 4, +$3.13 | 1742 / 18, -$2.07 | +$615.19 | $49 |
| jumpiest of the last hour, 10 min + 4 h: bar 1.6 | 11927 / 114, +$5.27 | 11980 / 86, +$4.74 | 2075 / 11, +$3.10 | 2445 / 15, +$2.89 | +$765.44 | $53 |
| jumpiest of the last hour, 10 min + 4 h: bar 1.7 | 10947 / 98, +$4.22 | 10838 / 64, +$4.37 | 1823 / 5, +$3.96 | 2108 / 11, +$2.22 | +$668.65 | $46 |
| jumpiest of the last hour, 10 min + 4 h: bar 1.8 | 9946 / 76, +$4.10 | 9728 / 46, +$4.16 | 1585 / 3, +$3.53 | 1818 / 7, +$2.12 | +$639.24 | $41 |
| jumpiest of the last hour, 10 min + 4 h: bar 1.9 | 9080 / 63, +$3.51 | 8744 / 34, +$3.81 | 1368 / 3, +$2.43 | 1566 / 3, +$2.41 | +$565.21 | $43 |
| jumpiest of the last hour, 10 min + 4 h: bar 2.0 | 8307 / 54, +$2.98 | 7848 / 29, +$3.09 | 1169 / 3, +$1.55 | 1324 / 2, +$1.94 | +$460.79 | $45 |
| jumpiest of the last hour, 4 h: bar 1.6 | 12682 / 140, +$5.75 | 12881 / 100, +$6.32 | 2282 / 15, +$3.85 | 2746 / 27, +$1.16 | +$881.89 | $51 |
| jumpiest of the last hour, 4 h: bar 1.7 | 11754 / 122, +$4.83 | 11833 / 78, +$5.88 | 2036 / 11, +$3.48 | 2430 / 21, +$1.08 | +$782.71 | $48 |
| jumpiest of the last hour, 4 h: bar 1.8 | 10813 / 107, +$4.05 | 10809 / 62, +$5.29 | 1824 / 6, +$4.13 | 2156 / 17, +$0.77 | +$694.22 | $40 |
| jumpiest of the last hour, 4 h: bar 1.9 | 9997 / 84, +$4.30 | 9848 / 50, +$4.75 | 1618 / 6, +$2.84 | 1897 / 10, +$1.77 | +$675.50 | $40 |
| jumpiest of the last hour, 4 h: bar 2.0 | 9231 / 73, +$3.75 | 8982 / 43, +$3.97 | 1427 / 5, +$2.20 | 1668 / 8, +$1.42 | +$571.80 | $43 |
| jumpiest of the last hour, 10 min: bar 1.6 | 13630 / 150, +$6.30 | 13928 / 120, +$5.92 | 2579 / 16, +$5.15 | 2998 / 35, -$0.34 | +$888.90 | $53 |
| jumpiest of the last hour, 10 min: bar 1.7 | 12714 / 128, +$5.57 | 12787 / 94, +$5.43 | 2309 / 10, +$5.32 | 2665 / 28, -$0.39 | +$806.96 | $41 |
| jumpiest of the last hour, 10 min: bar 1.8 | 11757 / 97, +$5.81 | 11647 / 68, +$5.41 | 2055 / 7, +$4.74 | 2327 / 17, +$1.22 | +$841.48 | $43 |
| jumpiest of the last hour, 10 min: bar 1.9 | 10803 / 87, +$4.48 | 10606 / 53, +$4.85 | 1806 / 6, +$3.38 | 2038 / 12, +$1.27 | +$693.84 | $45 |
| jumpiest of the last hour, 10 min: bar 2.0 | 9944 / 75, +$3.75 | 9615 / 44, +$4.03 | 1585 / 5, +$2.59 | 1742 / 8, +$1.43 | +$582.07 | $47 |

Difference a day against today's rule (whole days re-drawn 4,000 times):

- jumpiest of the last hour, 10 min + 4 h: bar 1.7: +$0.32, luck range -$0.42 to +$1.05
- jumpiest of the last hour, 10 min + 4 h: bar 1.8: +$0.14, luck range -$0.46 to +$0.76
- jumpiest of the last hour, 4 h: bar 1.7: +$1.01, luck range +$0.24 to +$1.74
- jumpiest of the last hour, 4 h: bar 1.8: +$0.48, luck range -$0.19 to +$1.12
- jumpiest of the last hour, 10 min: bar 1.7: +$1.16, luck range +$0.24 to +$2.06
- jumpiest of the last hour, 10 min: bar 1.8: +$1.36, luck range +$0.72 to +$2.02

17-day stretches of today's rule that made $2 or less: 6 of 150, the first starting 2026-12-02.

### Today's rule by week

| Week from | Bought bids | Lost | Average win per $1 bid | P&L |
|---|---|---|---|---|
| 2026-07-06 | 186 | 2 | 1.34c | +$2.77 |
| 2026-07-13 | 911 | 6 | 1.12c | +$24.68 |
| 2026-07-20 | 786 | 1 | 0.99c | +$40.62 |
| 2026-07-27 | 742 | 6 | 1.04c | +$9.97 |
| 2026-08-03 | 813 | 8 | 1.08c | +$3.96 |
| 2026-08-10 | 749 | 6 | 1.33c | +$23.09 |
| 2026-08-17 | 1036 | 2 | 1.33c | +$70.81 |
| 2026-08-24 | 1131 | 4 | 1.25c | +$60.37 |
| 2026-08-31 | 1090 | 9 | 1.46c | +$40.89 |
| 2026-09-07 | 1203 | 16 | 1.54c | +$13.75 |
| 2026-09-14 | 1411 | 8 | 1.26c | +$57.80 |
| 2026-09-21 | 1543 | 6 | 1.16c | +$71.38 |
| 2026-09-28 | 1462 | 14 | 1.12c | +$13.66 |
| 2026-10-05 | 1221 | 9 | 1.06c | +$22.86 |
| 2026-10-12 | 890 | 2 | 0.70c | +$25.40 |
| 2026-10-19 | 793 | 0 | 0.72c | +$34.14 |
| 2026-10-26 | 815 | 1 | 0.81c | +$33.64 |
| 2026-11-02 | 817 | 3 | 0.82c | +$21.88 |
| 2026-11-09 | 869 | 2 | 0.74c | +$26.28 |
| 2026-11-16 | 870 | 5 | 0.73c | +$7.92 |
| 2026-11-23 | 749 | 1 | 0.71c | +$25.86 |
| 2026-11-30 | 875 | 3 | 0.69c | +$17.88 |
| 2026-12-07 | 739 | 4 | 0.75c | +$9.25 |
| 2026-12-14 | 759 | 9 | 0.67c | -$23.77 |
| 2026-12-21 | 244 | 5 | 0.71c | -$19.88 |

### The real bot's own bought bids, each counted as $6 (jumpiest of 10 min, 1 h, 4 h)

Only shows what the bar would have skipped. It can't show the extra bids it would have made.

| Bar | | 23 Nov-6 Dec: bids / lost, P&L | 7-23 Dec: bids / lost, P&L |
|---|---|---|---|
| today | kept | 2152 / 3, +$75.11 | 2399 / 17, +$0.58 |
| 1.6 | kept | 1725 / 3, +$52.59 | 1971 / 9, +$23.96 |
| 1.6 | skipped | 427 / 0, +$22.52 | 428 / 8, -$23.38 |
| 1.8 | kept | 1401 / 2, +$43.20 | 1614 / 4, +$35.08 |
| 1.8 | skipped | 751 / 1, +$31.91 | 785 / 13, -$34.50 |
| 2.0 | kept | 1033 / 2, +$27.09 | 1219 / 2, +$29.14 |
| 2.0 | skipped | 1119 / 1, +$48.02 | 1180 / 15, -$28.56 |

### Today's rule per coin, real trade lists, scaled to $6 bids

| Coins | 24 Sep-27 Nov: bought / lost, a day | 27 Nov-6 Dec: bought / lost, a day | 7-23 Dec: bought / lost, a day | Biggest drop |
|---|---|---|---|---|
| BNB | 1280 / 4, +$0.61 | 187 / 0, +$0.69 | 255 / 3, -$0.51 | $15 |
| BTC | 1075 / 13, +$0.00 | 163 / 1, +$0.16 | 251 / 4, -$0.63 | $34 |
| DOGE | 1478 / 3, +$0.86 | 194 / 0, +$0.93 | 297 / 2, +$0.02 | $10 |
| ETH | 1178 / 7, +$0.31 | 134 / 0, +$0.54 | 195 / 2, -$0.24 | $10 |
| HYPE | 1310 / 5, +$0.50 | 207 / 1, +$0.24 | 288 / 5, -$1.09 | $25 |
| SOL | 1397 / 4, +$0.69 | 136 / 1, -$0.06 | 249 / 2, -$0.08 | $11 |
| XRP | 1433 / 6, +$0.60 | 154 / 0, +$0.67 | 227 / 1, +$0.18 | $12 |
| NEAR | 1553 / 5, +$0.64 | 217 / 0, +$0.95 | 327 / 2, +$0.08 | $18 |
| ZEC | 1353 / 5, +$0.44 | 223 / 1, +$0.33 | 327 / 0, +$0.82 | $13 |
| the bot's 7 | 9151 / 42, +$3.58 | 1175 / 3, +$3.17 | 1762 / 19, -$2.34 | $48 |
| NEAR + Zcash | 2906 / 10, +$1.08 | 440 / 1, +$1.27 | 654 / 2, +$0.91 | $12 |
| all 9 | 12057 / 52, +$4.65 | 1615 / 4, +$4.44 | 2416 / 21, -$1.43 | $48 |
| the 7 without Bitcoin | 8076 / 29, +$3.57 | 1012 / 2, +$3.01 | 1511 / 15, -$1.71 | $35 |
