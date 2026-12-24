# Rotten Tomatoes: wait on the nearly sure side in the last day and a half (24 Dec 2026)

**Verdict: rule S (films only) PASSES all six marks, but the unseen films alone are a thin win.** Working out the score from the reviews so far FAILED.
What pays is plain patience: people hurry to buy the long shot or to cash out a nearly sure rung. Nothing is built. Paper only until Jan says otherwise.

- **Most it can make a day:** about $1.10 on a $300 bank (2 to 3 films a week, so really about $8 every Monday).
- **Money needed:** $300, tied up from Saturday night to Monday. A $100 bet a rung, at most $200 a film.
- **Where it stops growing:** about $1,000 a rung (about $12 a day, needs about $12,000). Rough guess: the test never moves the price.
- **Bad day:** -$95 (worst seen, one lost rung). All three open bets lost at once would be -$300. That never happened.

## The rule (S)

Kalshi's "Rotten Tomatoes score above X" markets, films only, no TV shows. The score is read at 10:00 New York time, nearly always a Monday.
From 36 hours before the read to 1 hour before, look every hour, at every rung, both Yes and No.
If a waiting offer would sit at 90c to 98c, place it: 1c in front of the best buy order, or level with it when there is no room. The gap may be at most 10c.
It stands until the next look. Hold to the result. Waiting is free here.
We count only contracts really sold strictly below our price, so never first in line.
Example: "Above 60" has buyers at 93c and sellers at 96c. We offer 94c. It costs $94 for 100 shares and pays $100.

## Results, dollars per $100 bet

| Rule S | Bets | Films | Lost | Per $100 | Luck range |
|---|---|---|---|---|---|
| Picking films (Mar 2024 to Apr 2026) | 224 | 134 | 1 | +$4.49 | +$3.52 to +$5.46 |
| **Sealed films (27 Apr to 21 Dec 2026)** | 110 | 70 | 2 | **+$2.83** | +$0.28 to +$5.38 |
| All | 334 | 204 | 3 | +$3.95 | +$2.89 to +$5.01 |
| All, first half / second half | | | | +$3.95 / +$3.95 | |
| All, paying 1c more | | | 3 | +$2.87 | +$1.82 to +$3.91 |
| All, without the best 5 films | | | | +$3.74 | |

| Others | Bets | Per $100 | Verdict |
|---|---|---|---|
| Rule W: the same with TV shows, last 24 hours only | 343 | +$3.12 (sealed +$1.91, -$1.22 to +$5.03) | misses mark f, $0.90 a day |
| Rule C: buy No at Yes 50 to 75c early (old Polymarket lean) | 586 | -$2.92 on picking films | dropped |
| Buy now when the review count says 5c or more cheap, 48 h before | 88 | -$46.41 on picking films | dropped |
| Waiting, count known, cushion 1.5, last 24 h | 60 | -$3.75 on picking films | dropped |
| Waiting, count known, no cushion, last 24 h | 109 | +$1.01 on picking films | control |

## Why the count idea failed

Wikipedia edits gave an honest count and time for 88 of 162 picking films. In the last 24 hours only about 10 more reviews come for every 100 there.
Kalshi's traders know the count too, and fresher. Our chance missed more than Kalshi's price at every hour from 96 to 6.
The big cushions failed on TV shows. The Rings of Power stood at 84 from 37 reviews the day before, and was read at 92.
So "no TV" does the job the cushion was meant to do.

## Attacks on rule S (all films / sealed films)

- First in line when we bid in front: +$4.03 / +$2.99. Only half the contracts: +$3.61 / +$2.82.
- Offer 10 minutes late: +$3.97 / +$3.01. 30 minutes late: +$3.54 / +$1.69.
- $25 a rung: +$4.08 / +$3.90. $250 a rung on $3,000: +$3.92 / +$3.23. $1,000 a rung on $12,000: +$3.62 (all).
- Only markets with a clean read time: +$3.95. Yes side +$2.75, No side +$4.99.
- Really sold below our price in 36 hours, a rung: middle $1,069, one rung in five under $153.
- Earlier hours are worse: 60 to 24 hours before +$1.93, 84 to 48 hours before +$1.69.
- The shared exam says "Looks real", worst case per $100 +$0.61.

## Weak spots, read these before believing it

- The sealed win is about $260 with 2 lost bets. Three more lost bets would have wiped it out.
- The second half of the sealed films made about nothing (+$0.10), the first half +$5.20. With 1c more, the sealed luck range goes below $0 (-$0.76 to +$4.28).
- "No TV" was found by looking at the picking films. Only 2 of the 82 sealed names are TV shows, so it hardly mattered there.
- Two rules were scored on the same sealed films. That counts as two shots.
- Live order books were never seen. Our place in line is guessed from trades. Only a paper card can settle it.

## Backward look

The 3 lost bets: A Complete Unknown (Above 77, paid 98c, read at 77), one rung with 1 hour left at 92c (read at 95 for "above 95"),
and one at 91c with 11 hours left (read at 29 for "above 30"). All three were Yes, 1 or 2 points short. No bets on No lost.
"No only" is not a new rule: it was found by looking at everything.
Bids at 80 to 89c made +$5.19 (+$1.11 to +$9.26) on all films, sealed +$4.23 (-$2.23 to +$10.70). Bids under 80c: about $0.

## Versions and traps

- About 215 versions looked at: 72 price boxes, about 60 waiting windows, 27 bank sizes, 15 buy-now, 56 count and cushion, the rest checks.
- The Internet Archive route gave counts for one film only. Wikipedia: 109 of the 188 films added today had counts, 45 of the 62 before.
- `khouse.py` and `yesno.py` overwrite the first import folder: `tomato.py` puts it back.
- Nothing saved shows that the first helper opened the sealed films.

## Not checked

- Polymarket: its saved trades have no side and no order book, so a waiting offer can't be scored. Only the old price table exists.
- Whether Kalshi's film markets will still pay no-fee waiting orders later. All 3,191 markets so far did.

## Re-run

Pull `bt_cache/gap_tomato` from STORE_TAG=gap-store, then from gap-store-tomato. `python3 gaps/tomato_final.py sealed` (both rules),
`gaps/tomato_check.py` (attacks, sizes), `gaps/tomato_model.py` (counts), `gaps/tomato_test.py c|comb|waits` (first look). Rules: `tomato_rule.md`.
