# Copper, platinum and palladium: keep or drop? (7 Dec 2026)

`k15x.py metals` (paper only; history in `bt_cache/nf/k15x/`, run `python3 store.py pull bt_cache/nf/k15x` first).
Jan: "Can you test the small metals on a backtest instead of just live data from the paper? See how many would've
lost and if it's correct. A couple months."

## What was tested

`kc_maker_fxmetal`'s exact rule, metal by metal: from 5 to 1 minutes left, the leading side's best bid at 95c or more,
Kalshi's own settle number at least 2.3 usual moves on our side, bid 1c in front, $10 a bid, held to the end. One bid
a round, at the first whole minute where the rule passes. Filled only with contracts really sold into us (Kalshi's
trade list). The whole history Kalshi has: the metal rounds started mid-September, so this is **19 Sep to 7 Dec,
65 trading days (about 11 weeks)**. Copper's first three weeks of rounds have no settle number left at Kalshi, so they
can't be tested. Gold, silver and the currencies are shown as a yardstick (their downloads cover 1 Oct to 27 Nov).

## The answer in one table ($10 bids)

| Metal | Bets | Lost | Price says lost | Per $100 | Profit | A trading day | Worst day | Best day | Weeks ahead |
|---|---|---|---|---|---|---|---|---|---|
| Copper | 799 | 24 | 19 | -$0.76 | -$58.27 | -$0.90 | -$16.70 | +$5.90 | 5 of 13 |
| Platinum | 642 | 9 | 13 | +$0.61 | +$36.85 | +$0.57 | -$18.20 | +$6.38 | 8 of 13 |
| Palladium | 837 | 16 | 19 | +$0.27 | +$21.69 | +$0.33 | -$16.80 | +$6.41 | 7 of 12 |
| All three | 2,278 | 49 | 50 | +$0.00 | +$0.27 | +$0.00 | -$41.00 | +$16.58 | 6 of 13 |
| Gold | 1,430 | 8 | 18 | +$0.68 | +$95.18 | +$1.90 | -$14.85 | +$9.76 | 8 of 9 |
| Silver | 1,412 | 8 | 15 | +$0.53 | +$73.97 | +$1.64 | -$7.64 | +$6.11 | 7 of 9 |
| Currencies (5 pairs) | 3,899 | 53 | 73 | +$0.47 | +$173.89 | +$3.41 | -$33.14 | +$26.72 | 4 of 9 |

"Price says lost" = how many losses the prices we paid already expected (a 97c bid expects to lose 3 times in 100).
Losing about that many means the bid makes about nothing; losing fewer is where the money comes from.

- **Copper** is the only one losing more often than its price said: 24 lost where the price expected 19. That is
  -$58 in 11 weeks, about -90c a trading day, ahead in only 5 of 13 weeks. But 24 losses where 19 are expected happens
  by plain chance about 15 times in 100, and with three metals in the test, one of them looking this bad is about a
  coin flip. Exam: "Behind, but could be bad luck".
- **Platinum** lost fewer than its price said (9 against 13): +$37, about +57c a day. But it got worse over time:
  ahead early, behind since mid-November. Exam: "Ahead, but could be luck".
- **Palladium** is about even: 16 lost against 19 expected, +$22, about +33c a day. Exam "Ahead, but could be luck".
  Its 4 losses on the live paper card (64 bets) are mostly something the minute-by-minute history can't see (below).
- **All three together: +$0.27 in 11 weeks.** Zero, with a worst day of -$41. Gold made +$95, silver +$74 and the
  currencies +$174 over fewer days.

## Week by week

| Week of | Copper | Platinum | Palladium | All three | Gold | Silver |
|---|---|---|---|---|---|---|
| 14 Sep | +$0.80 | +$0.03 | - | +$0.83 | - | - |
| 21 Sep | +$22.49 | +$16.49 | +$15.47 | +$54.45 | - | - |
| 28 Sep | +$8.27 | +$19.77 | +$12.99 | +$41.03 | +$17.56 | +$8.70 |
| 05 Oct | +$5.43 | +$9.88 | -$4.90 | +$10.41 | +$28.41 | -$0.18 |
| 12 Oct | -$36.29 | +$11.48 | +$7.49 | -$17.32 | +$10.02 | +$10.68 |
| 19 Oct | -$18.89 | +$10.08 | +$8.41 | -$0.40 | +$9.97 | +$7.51 |
| 26 Oct | -$26.54 | -$9.26 | -$6.69 | -$42.49 | +$13.18 | +$20.08 |
| 02 Nov | -$4.35 | -$1.46 | -$7.58 | -$13.39 | +$17.62 | +$8.02 |
| 09 Nov | -$2.56 | -$13.28 | -$13.16 | -$29.00 | +$14.94 | -$0.78 |
| 16 Nov | -$2.09 | -$12.70 | -$6.86 | -$21.65 | -$22.67 | +$5.46 |
| 23 Nov | -$3.14 | +$7.80 | +$13.15 | +$17.81 | +$6.15 | +$14.48 |
| 30 Nov | -$2.10 | +$7.30 | +$2.87 | +$8.07 | - | - |
| 07 Dec | +$0.70 | -$9.28 | +$0.50 | -$8.08 | - | - |


## Three equal stretches of days: is one metal bad every time?

| Metal | 2026-09-19 to 2026-10-12 | 2026-10-13 to 2026-11-09 | 2026-11-10 to 2026-12-07 |
|---|---|---|---|
| Copper | +$31.63 (3 lost of 252) | -$78.07 (16 lost of 369) | -$11.83 (5 lost of 178) |
| Platinum | +$47.67 (1 lost of 237) | +$9.94 (3 lost of 238) | -$20.76 (5 lost of 167) |
| Palladium | +$26.91 (4 lost of 267) | -$8.80 (7 lost of 304) | +$3.58 (5 lost of 266) |
| All three | +$106.21 (8 lost of 756) | -$76.93 (26 lost of 911) | -$29.01 (15 lost of 611) |
| Gold | +$40.53 (1 lost of 314) | +$58.70 (2 lost of 683) | -$4.05 (5 lost of 433) |
| Silver | +$11.96 (2 lost of 251) | +$46.79 (3 lost of 712) | +$15.22 (3 lost of 449) |
| Currencies (5 pairs) | +$50.02 (6 lost of 589) | +$102.08 (26 lost of 1948) | +$21.79 (21 lost of 1362) |


A different metal leads the losses in each stretch: copper in October and early November, platinum in late
November, palladium on the live card. None of them is bad in all three stretches; copper comes closest (2 of 3).
Pooled, the three were well ahead in September and early October and behind since.

## Exam (luck bar for 3 metals)

- EXAM Copper: Behind, but could be bad luck | 799 bets | -$0.76 per $100 (luck -1.8 to 0.28) | halves -0.38 / -1.15
- EXAM Platinum: Ahead, but could be luck | 642 bets | +$0.61 per $100 (luck -0.2 to 1.41) | halves 2.13 / -0.87
- EXAM Palladium: Ahead, but could be luck | 837 bets | +$0.27 per $100 (luck -0.55 to 1.09) | halves 0.98 / -0.41
- EXAM All three: Ahead, but could be luck | 2278 bets | +$0.00 per $100 (luck -0.55 to 0.56) | halves 0.75 / -0.77
- EXAM Gold: Promising, needs more bets | 1430 bets | +$0.68 per $100 (luck 0.35 to 1.01) | halves 1.02 / 0.34
- EXAM Silver: Promising, needs more bets | 1412 bets | +$0.53 per $100 (luck 0.2 to 0.87) | halves 0.63 / 0.44
- EXAM Currencies (5 pairs): Ahead, but could be luck | 3899 bets | +$0.47 per $100 (luck 0.11 to 0.84) | halves 1.09 / -0.13

## The live card vs this history (soft spot)

On the same days as the live paper card (29 Nov-7 Dec) the history replay bids on copper 41 times (1 lost),
platinum 47 (1 lost), palladium 72 (1 lost); the live card has 31 / 28 / 64 bets and 0 / 0 / 4 lost, and only about
half of the rounds are the same. The live loop looks every 15 seconds; the history can only look at whole minutes.
Three of the 4 live palladium losses came from a price that jumped to 95c+ between two minute marks (for example
2 Dec 13:14 UTC: 93c at the minute, the live bot caught 96c a few seconds later, and the round flipped). So the
history misses some of the fast, bad bids, for every metal alike. That makes all the numbers above a bit kind, and
it can't tell which metal suffers most from it.

## Lost bids one by one

- Copper: 2026-09-30 07:30 UTC, yes at 98c, 3 min left, cushion 2.71, 10 contracts, -$9.80
- Copper: 2026-10-07 11:45 UTC, no at 97c, 4 min left, cushion 2.45, 10 contracts, -$9.70
- Copper: 2026-10-12 21:00 UTC, yes at 97c, 1 min left, cushion 3.20, 10 contracts, -$9.70
- Copper: 2026-10-13 19:45 UTC, yes at 98c, 1 min left, cushion 3.76, 10 contracts, -$9.80
- Copper: 2026-10-13 21:00 UTC, yes at 98c, 3 min left, cushion 2.90, 10 contracts, -$9.80
- Copper: 2026-10-14 12:30 UTC, yes at 99c, 1 min left, cushion 3.03, 10 contracts, -$9.90
- Copper: 2026-10-15 14:30 UTC, yes at 99c, 1 min left, cushion 2.61, 10 contracts, -$9.90
- Copper: 2026-10-16 05:00 UTC, no at 96c, 5 min left, cushion 2.92, 10 contracts, -$9.60
- Copper: 2026-10-19 05:30 UTC, yes at 97c, 2 min left, cushion 2.45, 10 contracts, -$9.70
- Copper: 2026-10-21 15:45 UTC, yes at 95c, 5 min left, cushion 2.51, 10 contracts, -$9.50
- Copper: 2026-10-22 15:30 UTC, yes at 97c, 3 min left, cushion 2.51, 10 contracts, -$9.70
- Copper: 2026-10-23 07:30 UTC, no at 99c, 1 min left, cushion 3.48, 10 contracts, -$9.90
- Copper: 2026-10-26 12:15 UTC, no at 97c, 2 min left, cushion 3.14, 10 contracts, -$9.70
- Copper: 2026-10-26 21:00 UTC, no at 97c, 1 min left, cushion 2.56, 10 contracts, -$9.70
- Copper: 2026-10-29 13:30 UTC, yes at 98c, 5 min left, cushion 3.02, 10 contracts, -$9.80
- Copper: 2026-10-29 21:00 UTC, no at 98c, 2 min left, cushion 2.79, 10 contracts, -$9.80
- Copper: 2026-10-30 03:00 UTC, no at 98c, 5 min left, cushion 3.18, 10 contracts, -$9.80
- Copper: 2026-11-03 01:00 UTC, yes at 97c, 1 min left, cushion 2.33, 10 contracts, -$9.70
- Copper: 2026-11-03 12:15 UTC, no at 98c, 5 min left, cushion 3.12, 10 contracts, -$9.80
- Copper: 2026-11-12 05:15 UTC, yes at 97c, 4 min left, cushion 3.77, 10 contracts, -$9.70
- Copper: 2026-11-12 05:45 UTC, yes at 96c, 5 min left, cushion 2.73, 10 contracts, -$9.60
- Copper: 2026-11-16 10:45 UTC, yes at 98c, 4 min left, cushion 2.95, 10 contracts, -$9.80
- Copper: 2026-11-27 13:15 UTC, yes at 97c, 5 min left, cushion 2.62, 10 contracts, -$9.70
- Copper: 2026-12-01 01:00 UTC, no at 99c, 1 min left, cushion 2.87, 10 contracts, -$9.90
- Platinum: 2026-09-24 00:30 UTC, no at 97c, 2 min left, cushion 2.79, 10 contracts, -$9.70
- Platinum: 2026-10-29 17:15 UTC, yes at 99c, 4 min left, cushion 2.56, 10 contracts, -$9.90
- Platinum: 2026-10-30 08:00 UTC, no at 98c, 3 min left, cushion 3.10, 10 contracts, -$9.80
- Platinum: 2026-11-03 12:15 UTC, no at 99c, 3 min left, cushion 2.73, 10 contracts, -$9.90
- Platinum: 2026-11-12 05:15 UTC, yes at 98c, 5 min left, cushion 2.45, 10 contracts, -$9.80
- Platinum: 2026-11-12 12:45 UTC, no at 98c, 2 min left, cushion 2.43, 10 contracts, -$9.80
- Platinum: 2026-11-17 19:15 UTC, no at 98c, 1 min left, cushion 2.32, 10 contracts, -$9.80
- Platinum: 2026-11-19 15:15 UTC, yes at 98c, 1 min left, cushion 2.56, 10 contracts, -$9.80
- Platinum: 2026-12-07 03:30 UTC, yes at 98c, 5 min left, cushion 2.53, 10 contracts, -$9.80
- Palladium: 2026-09-25 08:30 UTC, no at 97c, 4 min left, cushion 2.39, 10 contracts, -$9.70
- Palladium: 2026-09-30 21:00 UTC, yes at 98c, 4 min left, cushion 3.07, 10 contracts, -$9.80
- Palladium: 2026-10-08 05:45 UTC, yes at 97c, 2 min left, cushion 2.98, 10 contracts, -$9.70
- Palladium: 2026-10-11 22:30 UTC, no at 96c, 4 min left, cushion 2.85, 10 contracts, -$9.60
- Palladium: 2026-10-15 14:30 UTC, yes at 98c, 1 min left, cushion 2.75, 10 contracts, -$9.80
- Palladium: 2026-10-19 00:15 UTC, yes at 98c, 1 min left, cushion 2.39, 10 contracts, -$9.80
- Palladium: 2026-10-27 10:45 UTC, no at 98c, 1 min left, cushion 3.99, 10 contracts, -$9.80
- Palladium: 2026-10-28 10:00 UTC, no at 98c, 5 min left, cushion 2.75, 10 contracts, -$9.80
- Palladium: 2026-11-03 03:00 UTC, yes at 98c, 3 min left, cushion 3.09, 10 contracts, -$9.80
- Palladium: 2026-11-03 13:30 UTC, no at 98c, 5 min left, cushion 2.33, 10 contracts, -$9.80
- Palladium: 2026-11-09 13:00 UTC, no at 97c, 5 min left, cushion 2.50, 10 contracts, -$9.70
- Palladium: 2026-11-10 16:00 UTC, yes at 96c, 5 min left, cushion 2.42, 10 contracts, -$9.60
- Palladium: 2026-11-11 17:15 UTC, no at 96c, 4 min left, cushion 2.32, 10 contracts, -$9.60
- Palladium: 2026-11-17 08:00 UTC, yes at 98c, 2 min left, cushion 2.30, 10 contracts, -$9.80
- Palladium: 2026-11-19 07:00 UTC, no at 98c, 3 min left, cushion 2.32, 10 contracts, -$9.80
- Palladium: 2026-12-04 12:30 UTC, no at 97c, 2 min left, cushion 2.44, 10 contracts, -$9.70


## Verdict

- **Is one metal clearly bad? No.** Copper is the weakest (behind overall, more losses than its price expected),
  but it is within what luck does to one of three metals. Platinum and palladium are about even.
- **Is dropping them right? Yes, for money we care about.** Together the three made $0 in 11 weeks at $10 bids,
  with -$41 bad days. Gold, silver and the currencies each made money in most weeks. Dropping the three loses
  nothing on average and takes their -$41 days off the card.
- **Per metal:** copper: drop (weakest, behind in 2 of 3 stretches). Platinum: drop (ahead overall, but behind since
  mid-November, and nothing to gain on average). Palladium: drop (about even in history; the live losses are the
  fast-jump kind, which history can't see).
- **Nothing to change on paper:** `kc_maker_fxmetal` keeps the three and `kc_maker_fxmetal_nosmall` runs without
  them since 7 Dec, so the two cards keep checking this. If a real bot ever runs the fx metals rule, start it without
  copper, platinum and palladium.

Ceiling (rough guess): the three small metals together make about $0 a day at $10 bids; their bad day is about -$40
at $10 (-$200 at $50). Dropping them costs about nothing and needs no money.

## Further back: 2 years of the metal prices themselves (added 7 Dec evening)

Jan: "Check with more backtesting. Further back." Kalshi's metal rounds only exist since mid-September, so there are no
Kalshi prices to test before that. What can go further back is the metal price itself. Kalshi settles on Pyth, whose
free history was shut down in August 2026, so `pythmetal.py` downloads Dukascopy's free 1-minute prices (no key) from
January 2025 to 6 December 2026, about 23 months. About a quarter of the days failed to download and are simply
missing, the same way for every metal.

On those prices it builds made-up 15-minute rounds (:00, :15, :30, :45, start price = the price at the start) and runs
the fxmetal cushion check: from 5 to 1 minutes left, the first minute where the price is 2.3 usual moves from the start
price. Then: did the round flip anyway? There are no Kalshi prices here, so this counts flips only, not dollars.

Does this source agree with Kalshi? Same round result in 3,347 of 3,409 gold rounds, 3,534 of 3,606 silver, 4,173 of
4,442 copper, 3,281 of 3,438 platinum, 2,693 of 2,826 palladium. Good for gold and silver, a bit looser for the small
metals (their prices differ more between sources).

### Flips per 100 signals, month by month (signals in brackets)

| Month | Copper | Platinum | Palladium | Gold | Silver |
|---|---|---|---|---|---|
| 2025-01 | 0.9 (664) | 0.7 (549) | 0.6 (675) | 1.2 (743) | 0.4 (556) |
| 2025-02 | 0.7 (600) | 0.6 (1008) | 1.7 (716) | 0.7 (712) | 1.1 (751) |
| 2025-03 | 0.3 (890) | 0.2 (846) | 0.9 (746) | 1.2 (1010) | 0.7 (565) |
| 2025-04 | 0.5 (1061) | 0.3 (878) | 0.7 (598) | 0.6 (834) | 0.9 (1024) |
| 2025-05 | 0.6 (970) | 0.8 (864) | 0.7 (972) | 0.8 (477) | 0.4 (505) |
| 2025-06 | 0.9 (540) | 0.7 (576) | 0.9 (747) | 0.8 (729) | 0.4 (725) |
| 2025-07 | 0.6 (845) | 0.7 (546) | 0.6 (1046) | 0.6 (938) | 0.7 (974) |
| 2025-08 | 0.9 (650) | 0.6 (496) | 0.8 (629) | 0.4 (976) | 0.2 (500) |
| 2025-09 | 1.0 (688) | 0.3 (883) | 0.5 (791) | 0.7 (1075) | 0.6 (1054) |
| 2025-10 | 0.7 (730) | 0.1 (898) | 0.9 (941) | 0.5 (1070) | 1.3 (1085) |
| 2025-11 | 0.8 (609) | 0.9 (646) | 0.6 (787) | 0.7 (868) | 1.4 (720) |
| 2025-12 | 0.6 (972) | 0.5 (765) | 0.7 (908) | 0.6 (696) | 1.0 (600) |
| 2026-01 | 0.8 (595) | 0.2 (895) | 0.5 (767) | 0.4 (942) | 0.7 (565) |
| 2026-02 | 0.7 (406) | 0.5 (747) | 1.0 (928) | 0.6 (682) | 0.9 (557) |
| 2026-03 | 1.1 (640) | 0.4 (796) | 0.3 (943) | 0.5 (651) | 0.9 (922) |
| 2026-04 | 0.6 (995) | 0.5 (782) | 0.4 (963) | 0.7 (460) | 0.5 (785) |
| 2026-05 | 0.9 (659) | 1.0 (502) | 0.7 (679) | 0.7 (838) | 0.5 (975) |
| 2026-06 | 0.2 (457) | 0.6 (857) | 0.9 (582) | 0.6 (670) | 0.5 (740) |
| 2026-07 | 0.7 (874) | 1.1 (976) | 0.7 (866) | 0.3 (643) | 0.8 (661) |
| 2026-08 | 1.5 (599) | 0.6 (541) | 0.4 (787) | 0.8 (1059) | 0.9 (637) |
| 2026-09 | 0.8 (890) | 0.1 (719) | 0.7 (597) | 1.0 (899) | 0.6 (465) |
| 2026-10 | 1.0 (580) | 0.8 (629) | 0.4 (537) | 0.7 (937) | 0.8 (1049) |
| 2026-11 | 0.6 (647) | 0.4 (764) | 0.2 (613) | 0.7 (1039) | 0.7 (921) |
| 2026-12 | 0.5 (194) | 0.0 (93) | 0.8 (132) | - | 2.7 (146) |


| Metal | Before 19 Sep 2026: signals / flips / per 100 | Since 19 Sep: signals / flips / per 100 | Months worse than 2.5 per 100 |
|---|---|---|---|
| Copper | 15,084 / 112 / 0.74 | 1,671 / 12 / 0.72 | 0 of 21 |
| Platinum | 15,456 / 84 / 0.54 | 1,800 / 9 / 0.50 | 0 of 21 |
| Palladium | 16,399 / 117 / 0.71 | 1,551 / 5 / 0.32 | 0 of 21 |
| Gold | 16,679 / 116 / 0.70 | 2,269 / 15 / 0.66 | 0 of 21 |
| Silver | 15,138 / 115 / 0.76 | 2,344 / 19 / 0.81 | 0 of 21 |


**On their own, the small metals' prices are as calm as gold and silver.** Copper flipped 0.74 times per 100 signals
over 21 months, platinum 0.54, palladium 0.71, gold 0.70, silver 0.76. No month of any metal came near the 2 in 100
where the bid stops paying. So the price swings are not what makes the small metals worse.

### So why do they lose on Kalshi? Same weeks, side by side

| Metal | Price alone: flips per 100 signals | Kalshi filled bets: lost per 100 | Kalshi average price | Break-even per 100 |
|---|---|---|---|---|
| Copper | 0.72 (1,671 signals) | 3.00 (799 bets) | 97.7c | 2.3 |
| Platinum | 0.50 (1,799 signals) | 1.40 (642 bets) | 98.0c | 2.0 |
| Palladium | 0.32 (1,548 signals) | 1.91 (837 bets) | 97.8c | 2.2 |
| Gold | 0.73 (1,906 signals) | 0.56 (1,430 bets) | 98.8c | 1.2 |
| Silver | 0.71 (1,961 signals) | 0.57 (1,412 bets) | 98.9c | 1.1 |

This is the real answer. On gold and silver, the bets that really get filled lose about as often as the price alone
flips (0.56 against 0.73). On the small metals, the filled bets lose **2 to 6 times more often** than the price alone
would say: copper 3.00 against 0.72, palladium 1.91 against 0.32, platinum 1.40 against 0.50. Copper loses more often
than its price can carry (3.00 against a break-even of 2.3).

The likely reason: the small metals are thin markets (3-5 million contracts in 3 days against 118 million for gold).
When a round is about to flip, someone who sees it coming sells into our waiting bid; when it is safe, few sellers come
and our bid often doesn't fill. With gold and silver there are so many ordinary trades that this hardly shows. The
looser source agreement on the small metals points the same way: their price is less settled between feeds, so a
faster or better feed has more to pick off.

### What this changes

- The 2-year history can't say how much money the small metals would have made (there was no Kalshi market), but it
  rules out "a bad stretch of prices". The weakness is in who sells to us on Kalshi, so it is likely to stay.
- That makes the case for dropping all three stronger than the 11 weeks alone, and it fits why a different metal was
  the bad one each time: all three have the same problem, and chance decides which one shows it most in a given week.
- Platinum and palladium still made small profits in the 11 weeks because their prices are a bit lower (98.0c and
  97.8c), which leaves room for more losses. That room is thin: 1.4 and 1.9 losses per 100 against 2.0 and 2.2.
- Same verdict: keep the two paper cards as they are, and leave the three small metals out of any real bot.

Run it: `python3 store.py pull bt_cache/nf/pyth bt_cache/nf/k15x && python3 pythmetal.py run`.
