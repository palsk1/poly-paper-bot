# Bitcoin 5-minute seller, fixed re-check on fresh days (8 Dec 2026)

Jan, 8 Dec (via the project chat): "then we should find a third option", a crypto money stream next to the real
Kalshi 15-minute bot that doesn't touch its rounds. PAPER ONLY, research.

## What was tested

The rule found on 27 Nov (`backtest/refee_swing.md`), written down then and NOT changed since:
keep 5-share waiting offers on both sides of Polymarket's Bitcoin 5-minute Up book, but only while each offer is
**at least 4c on the safe side of the fair price** from Binance (sell Up at fair + 4c or more, buy Up at fair - 4c
or less); react in **0.1 s**; stay out of the **first 12 s** of each window (the box's feed is nearly blind there);
held to the result; fills only from real trades after the shares in line ahead of us. Fee as charged (0.05 since
21 Nov; the seller pays none). The re-check was promised for 28 Nov-4 Dec and never run; now run on
**28 Nov-8 Dec, 11 days, 2,922 windows** the rule had never seen (speed box logs, release `speed-data`).

## Result

| Rule (11 fresh days) | Fills | Per $100, before reward | P&L |
|---|---|---|---|
| **4c safe side, 0.1 s (the fixed rule)** | 33,064 | **+$2.41** (luck range +$0.49 to +$4.24) | +$1,237 |
| 4c safe side, 0.25 s | 30,866 | +$0.47 (-$1.29 to +$2.35) | +$230 |
| 2c safe side, 0.1 s | 41,047 | +$1.98 | +$1,353 |
| 0c safe side, 0.1 s | 51,045 | +$0.81 | +$752 |
| Plain (always at the best price) | 87,877 | -$2.13 (down all 11 days) | -$4,067 |
| Pull on a 2c Binance move | 87,259 | -$0.33 | -$605 |

Exam (fixed beforehand, so 1 try, seller reward included): **"Looks real"**, +$2.96 per $100 on 2,918 windows,
luck range +$1.16 to +$4.75, both halves ahead (+$2.55 / +$3.39), worst case per $100 +$1.51.
Before, it was +$2.45 (21-26 Nov) and +$5.21 (27 Nov), so the size held.

**But:** 3 days (3, 4 and 7 Dec) made almost all of it. Without them: +$0.18 per $100 ($64 in 8 days).
By day (before reward): 28 Nov -$72, 29 Nov +$111, 30 Nov +$289, 1 Dec -$5, 2 Dec -$85 (half a day of logs),
3 Dec +$427, 4 Dec +$447, 5 Dec -$24, 6 Dec -$147, 7 Dec +$298, 8 Dec -$3 (to ~19:00 UTC).
Speed matters a lot: at 0.25 s the lead is about gone.

## Small-bank version (5-share offers, at most 5 shares one way, 10 a side per window)

| Reaction | Money tied up in all | Per $100 | A day (avg) | Worst day | Most out in one window |
|---|---|---|---|---|---|
| 0.05 s | $16,459 | +$4.25 | +$63.57 | -$23 | $19 |
| 0.1 s | $16,694 | +$3.21 | +$48.69 | -$47 | $20 |
| 0.15 s | $16,847 | +$2.60 | +$39.77 | -$20 | $24 |

(before the reward; money comes back every 5 minutes, so $20-25 a window is the whole bank needed.)

## Ceiling (rough guess, count on a fraction)

- **Most in an average day:** paper says ~$40-50 at the small size; with 3 of 11 days carrying it and our offer not
  really in the line, count on **$0-15 a day** until a live test says more.
- **Money needed:** about $50-100 on Polymarket (at most ~$25 out in one window, back every 5 minutes).
- **Stops growing:** unknown; at 5-share offers we are small. Bigger offers get picked off more.
- **Bad day:** about -$50 at the small size.

## Why to doubt it

- Our offer is not in the real log. A buyer who took "ours" would not have taken someone else's, and the line
  ahead of us is a guess from the shown size.
- The speed box is in Stockholm; Polymarket's servers are in London (~30 ms). 0.1 s includes that; 0.25 s kills it.
- The real speed bot (the buyer side) looked good on the same logs and got most orders killed live (26 Nov).
  A seller's pull is not held by Polymarket's 150 ms buy delay, which is exactly what this rule needs, but that is
  untested with real orders.
- Seller rebates: Polymarket now pays them by "maker tier"; small makers may get nothing, so use the
  before-reward numbers.

## How it was run

Download `speed-20261128..20261208.jsonl.gz` from release `speed-data` (REST asset download), then
`MAKER5M_CACHE=<dir> python3 maker5m.py prep <files>`; replay with `MAKER5M_FIRST=12 MAKER5M_FEE=actual` and
`maker5m.run_all(days, 100, "guard", guard=0.04)` (`summary()` for the table; small bank: `cap=5, side_max=10`).
