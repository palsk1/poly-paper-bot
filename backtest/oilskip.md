# Oil: could the double losses have been avoided? (7 Dec 2026)

Jan, 7 Dec, after `kc_maker_oil` lost Brent (-$9.80) and WTI (-$9.86) in the same window on its first day:
"Couldn't have been avoided?" -> "Do it". Tool: `python3 k15x.py oil` (after `store.py pull bt_cache/nf/k15x`).

The card's rule (kc_maker_fxmetal's: 5 to 1 minutes left, leader's best bid 95c+, cushion 2.3 on Kalshi's own
number, bid 1c in front, $10, fills only from contracts really sold into us) replayed by the minute on Brent + WTI,
then three ways to dodge the loss: no last-minute bid, a higher cushion bar, only one oil bid per window.

## In plain words

- **A higher bar is the one that works.** Cushion 2.6 instead of 2.3: 2,155 bets, 12 lost (31 with the real rule),
  +$190 instead of +$122 over 76 days at $10 bids, about **+$2.50 a day instead of +$1.60**, both halves about +$95.
  The exam says "Looks real". It would have skipped both of today's losses (cushions 2.33 and 2.51).
- **No last-minute bid** makes less (+$92): it skips more wins than losses on oil.
- **One oil bid per window** ends the double losses (0 instead of 2 windows) and lowers the worst day (-$26 instead
  of -$36), but makes about the same money (+$117). Brent and WTI only lost together twice in 76 days; most oil losses
  come one at a time.
- **Catch:** found by looking (8 bars tried). But the bars line up smoothly (2.5 to 3.0 all beat 2.3), and the 6 Dec
  sweep already saw "higher looked better for oil". A 15-second loop bids the moment a window first clears the bar,
  so on the live card most oil bids sit just above 2.3 (26 of 38 under 2.6): the bar matters more there, the same story
  as the real crypto bot's move from 2.0 to 2.3. The fair next step is a paper twin at 2.6 next to the card.

## Rules side by side

| Rule | Bets | Lost | Windows where both oils lost | Profit | A day | Worst day | First half | Second half |
|---|---|---|---|---|---|---|---|---|
| Real rule (the paper card) | 2,524 | 31 | 2 | +$122.11 | +$1.61 | -$35.57 | +$73.52 | +$48.59 |
| No bid with 1 minute left | 1,809 | 25 | 2 | +$92.24 | +$1.21 | -$37.20 | +$40.96 | +$51.28 |
| Higher bar: cushion 2.6 | 2,155 | 12 | 1 | +$189.53 | +$2.49 | -$27.17 | +$94.53 | +$95.01 |
| Higher bar: cushion 3.0 | 1,731 | 7 | 1 | +$137.61 | +$1.81 | -$18.34 | +$81.08 | +$56.53 |
| One oil bid per window | 2,157 | 24 | 0 | +$117.25 | +$1.54 | -$26.46 | +$76.78 | +$40.47 |
| One per window + no last minute | 1,535 | 19 | 0 | +$92.52 | +$1.22 | -$27.63 | +$47.81 | +$44.71 |

- EXAM Real rule (the paper card): Promising, needs more bets | 2524 bets | +$0.50 per $100 (luck 0.1 to 0.89)

Cushion bars one by one (real rule otherwise, $10 bids, profit / first half / second half):

| Bar | Bets | Lost | Profit | First half | Second half |
|---|---|---|---|---|---|
| 2.3 (card) | 2,524 | 31 | +$122 | +$74 | +$49 |
| 2.4 | 2,394 | 26 | +$125 | +$66 | +$59 |
| 2.5 | 2,283 | 17 | +$177 | +$79 | +$98 |
| 2.6 | 2,155 | 12 | +$190 | +$95 | +$95 |
| 2.7 | 2,022 | 11 | +$167 | +$92 | +$74 |
| 2.8 | 1,915 | 11 | +$139 | +$83 | +$56 |
| 3.0 | 1,731 | 7 | +$138 | +$76 | +$62 |
| 3.3 | 1,448 | 3 | +$127 | +$65 | +$62 |

Live card (first day, 7 Dec): 38 bets, 2 lost, -$11.87; the 12 bets with a cushion of 2.6+ made +$2.65, 0 lost.

## Ceiling (rough guess)

- Most in an average day: about $2.50 at $10 bids, maybe $10-12 at $50 bids (whole fills thin out from ~$50).
- Money needed: $100 at $10 bids, about $300 at $50.
- Stops growing: about $50 a bid.
- Bad day: about -$27 at $10 bids (worst day in history at 2.6).

## Exams and lost bids

- EXAM No bid with 1 minute left: Ahead, but could be luck | 1809 bets | +$0.52 per $100 (luck 0.02 to 1.03)
- EXAM Higher bar: cushion 2.6: Looks real | 2155 bets | +$0.90 per $100 (luck 0.61 to 1.2)
- EXAM Higher bar: cushion 3.0: Promising, needs more bets | 1731 bets | +$0.82 per $100 (luck 0.52 to 1.11)
- EXAM One oil bid per window: Promising, needs more bets | 2157 bets | +$0.56 per $100 (luck 0.18 to 0.94)
- EXAM One per window + no last minute: Promising, needs more bets | 1535 bets | +$0.62 per $100 (luck 0.14 to 1.1)

Lost bids of the real rule one by one:

- WTI oil: window ending 2026-09-22 02:00 UTC, no at 99c, 2 min left, cushion 2.55, -$9.92
- WTI oil: window ending 2026-09-30 06:00 UTC, yes at 98c, 2 min left, cushion 2.41, -$9.78
- WTI oil: window ending 2026-10-02 14:00 UTC, yes at 99c, 3 min left, cushion 2.54, -$9.91
- WTI oil: window ending 2026-10-05 02:30 UTC, no at 98c, 1 min left, cushion 2.97, -$9.84
- WTI oil: window ending 2026-10-06 03:15 UTC, no at 98c, 2 min left, cushion 2.42, -$9.80
- WTI oil: window ending 2026-10-07 06:00 UTC, no at 96c, 4 min left, cushion 2.63, -$9.61
- WTI oil: window ending 2026-10-07 08:00 UTC, yes at 97c, 5 min left, cushion 3.32, -$9.74
- WTI oil: window ending 2026-10-13 23:15 UTC, no at 97c, 3 min left, cushion 2.37, -$9.71
- WTI oil: window ending 2026-10-16 12:00 UTC, yes at 99c, 5 min left, cushion 2.63, -$9.86
- WTI oil: window ending 2026-10-23 08:30 UTC, no at 95c, 2 min left, cushion 2.55, -$9.51
- WTI oil: window ending 2026-10-24 00:45 UTC, no at 96c, 3 min left, cushion 2.44, -$9.60
- WTI oil: window ending 2026-10-27 16:00 UTC, yes at 100c, 2 min left, cushion 2.34, -$9.97
- WTI oil: window ending 2026-10-28 03:00 UTC, no at 99c, 2 min left, cushion 2.57, -$9.86
- WTI oil: window ending 2026-11-03 09:15 UTC, no at 98c, 2 min left, cushion 2.40, -$9.85
- WTI oil: window ending 2026-11-03 12:15 UTC, yes at 98c, 4 min left, cushion 2.98, -$9.83
- WTI oil: window ending 2026-11-06 05:30 UTC, no at 98c, 1 min left, cushion 2.41, -$9.82
- WTI oil: window ending 2026-11-06 08:30 UTC, no at 97c, 5 min left, cushion 2.46, -$9.67
- Brent oil: window ending 2026-11-09 22:30 UTC, yes at 98c, 1 min left, cushion 2.43, -$9.80
- Brent oil: window ending 2026-11-12 15:30 UTC, yes at 98c, 4 min left, cushion 2.45, -$9.80
- WTI oil: window ending 2026-11-12 15:30 UTC, yes at 98c, 4 min left, cushion 2.42, -$9.78
- WTI oil: window ending 2026-11-13 01:15 UTC, no at 97c, 1 min left, cushion 2.30, -$9.70
- WTI oil: window ending 2026-11-23 09:30 UTC, no at 99c, 4 min left, cushion 2.42, -$9.89
- Brent oil: window ending 2026-11-23 14:00 UTC, no at 99c, 5 min left, cushion 4.55, -$9.90
- WTI oil: window ending 2026-11-23 14:00 UTC, no at 100c, 5 min left, cushion 5.10, -$9.96
- Brent oil: window ending 2026-11-23 22:00 UTC, yes at 98c, 3 min left, cushion 2.41, -$9.80
- Brent oil: window ending 2026-11-26 16:45 UTC, yes at 99c, 2 min left, cushion 2.34, -$9.90
- Brent oil: window ending 2026-11-27 21:45 UTC, yes at 96c, 2 min left, cushion 3.10, -$9.60
- Brent oil: window ending 2026-12-02 03:00 UTC, no at 98c, 1 min left, cushion 2.45, -$9.80
- WTI oil: window ending 2026-12-02 19:30 UTC, no at 95c, 3 min left, cushion 3.07, -$9.51
- Brent oil: window ending 2026-12-04 08:00 UTC, yes at 98c, 1 min left, cushion 2.36, -$9.80
- WTI oil: window ending 2026-12-04 13:15 UTC, no at 95c, 4 min left, cushion 2.54, -$9.51

Soft spots: a by-the-minute replay of a 15-second loop (the loop bids earlier, at lower cushions); WTI history only
from mid-Sep and Brent from 21 Oct (Kalshi's settle number is gone before that); 76 days.
