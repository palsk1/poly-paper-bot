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
