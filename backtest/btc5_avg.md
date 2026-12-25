# Bitcoin 5-minute seller, priced on the 60-second average

## Written down before the check (25 Dec 2026, before 28 Nov-8 Dec was run)
Since 14 Aug 2026 Polymarket's 5-minute crypto rounds start and end on a 60-second Chainlink average. The fair price behind
`btc5_seller` (`maker5m.window_fair`) acts as if one single price at the end decides. New fair price (`maker5m.window_fair_avg`):
- start = average of Binance's price over the 60 s before the round;
- 60 s or more left: today's price, swing counted over (time left - 40 s);
- under 60 s left: the seconds of the last minute that are already known, plus today's price for the rest.

Everything else is `btc5_seller`'s frozen rule: 4c safe side, 5 shares, at most 5 one way and 10 a side, 0.1 s, not in the first
12 s or last 20 s, held to the result. One version, no tuning. Found on 9-23 Dec: +$1,034 on $32,153 (card today: -$121),
11 of 15 days ahead, but the last four days lost $213.

**Check, scored once on 28 Nov-8 Dec:** it holds up if it is ahead in total, ahead of today's fair price on the same days, and
ahead on more than half of the days. Jan has said yes to the twin paper card either way (25 Dec, "Both").

## Result (25 Dec, scored once): it held up
28 Nov-8 Dec, 2,983 rounds, the days it had never seen:

| | Money put in | Profit | Days ahead | Worst day | A quarter second late |
|---|---|---|---|---|---|
| Today's card's fair price | $16,979 | +$575.57 | 7 of 11 | -$46.78 | +$309.56 |
| 60-second average | $24,230 | **+$1,620.91** | **11 of 11** | +$50.74 | +$1,387.66 |

All three written bars passed. Without its three best days: +$993. Shared exam: "Looks real" (+$2.77 per $100 when every round
counts as a $20 bet, worst case +$2.40). So on these days the profit is spread out over the days.

**What speaks against it.**
- 20, 21, 22 and 23 Dec all lost, -$213 together, the only losing days of 26. Polymarket changed exchange on 14 Dec, so the easy
  days may be over. 14-23 Dec as a whole: +$607.
- Paper fills. The replay takes real buyers from the speed box's recording, but our offer was never in the line.
- Everything is the same 26 days of Bitcoin.

**Rough ceiling:** about $100 on an average day on paper (+$2,655 in 26 days); count on $0-15 until real orders show it. Money needed
$50-100 (most out in one round on 23 Dec: $26, back every 5 minutes). Size where it stops growing: unknown. Bad day: about -$100.

**Now:** paper card `btc5_avg` (Jan, 25 Dec: "Both"), scored once a day from 25 Dec next to `btc5_seller`, which is unchanged. First
look about 8 Jan. No real money and no change on any server.

## Day by day
28 Nov-8 Dec is the check, 9-23 Dec is where the idea was found.

| Day | Today's fair price | 60-second average | 60-second average, a quarter second late |
|---|---|---|---|
| 28 Nov | -$19.81 | +$50.74 | +$15.49 |
| 29 Nov | +$51.85 | +$107.65 | +$79.35 |
| 30 Nov | +$101.24 | +$208.15 | +$159.47 |
| 1 Dec | -$23.64 | +$94.67 | +$89.11 |
| 2 Dec | -$23.37 | +$122.05 | +$109.34 |
| 3 Dec | +$156.26 | +$191.75 | +$194.79 |
| 4 Dec | +$128.12 | +$200.98 | +$248.21 |
| 5 Dec | +$60.21 | +$153.43 | +$140.54 |
| 6 Dec | -$46.78 | +$140.96 | +$112.11 |
| 7 Dec | +$98.07 | +$218.73 | +$198.22 |
| 8 Dec | +$93.42 | +$131.80 | +$41.03 |
| 9 Dec | -$39.96 | +$27.33 | +$27.91 |
| 10 Dec | -$29.19 | +$94.90 | +$64.94 |
| 11 Dec | +$32.63 | +$181.19 | +$224.15 |
| 12 Dec | -$3.94 | +$55.05 | +$5.91 |
| 13 Dec | -$21.20 | +$68.81 | +$24.86 |
| 14 Dec | +$11.32 | +$53.89 | +$38.40 |
| 15 Dec | +$26.61 | +$163.67 | +$106.80 |
| 16 Dec | -$40.00 | +$174.10 | +$231.06 |
| 17 Dec | +$118.87 | +$277.02 | +$302.19 |
| 18 Dec | -$49.07 | +$122.64 | -$24.46 |
| 19 Dec | +$4.89 | +$28.76 | +$31.91 |
| 20 Dec | -$0.09 | -$55.20 | -$54.81 |
| 21 Dec | +$15.11 | -$47.12 | -$50.53 |
| 22 Dec | -$47.91 | -$11.48 | -$75.13 |
| 23 Dec | -$98.71 | -$99.10 | -$181.05 |

Run again: `python3 btc5seller.py paper` scores new days for both cards; `maker5m.run_all(days, ms, rule, fair=maker5m.window_fair_avg)`
runs the averaged price on days prepared with `maker5m.py prep`.
