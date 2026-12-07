# Combo house loss filters: rules written down before the held-back days were opened (3 Dec 2026)

Search days: parlays sold 11-22 Nov 2026 (8,497 finished paper bets under rule `main`). Held-back days: parlays sold
25 Nov-2 Dec (about 5,600 finished bets). Nothing below was looked at on the held-back days before this file was
committed. Tool: `combolosses.py`.

What the search days showed (per $100 at risk, rule `main` = 2-4 legs, no same game, legs x 1.05):
- 2-leg parlays lost: -$3.62 on 3,145 bets. 3-4 legs made +$4.54 on 5,352.
- The 2-leg loss sits in parlays sold again and again: the first time we sell an exact 2-leg combo about $0
  (-$0.25, 2,551 bets); the 2nd-3rd time -$10.12 (388); 4th time on -$33.05 (206).
- 2-leg parlays whose most likely leg is at 70c or more: about -$11 on 1,086 bets.

Rules to score once on the held-back days (all on top of `main`, same price):
- **P1 (first pick): no 2-leg parlays** (3-4 legs only).
- **P2: sell an exact combo only once** (skip a request when we already sold that same combo before, any number of legs).
- **P3: P2, and also skip 2-leg parlays whose most likely leg is at 70c or more.**
- **P4: P1, plus 5-6 leg parlays** (no same game, legs x 1.05).
- **P5: P1, with 3-leg parlays priced at legs x 1.03** (4 legs stay x 1.05).

Pass for a rule: on the held-back days it is ahead of plain `main` per $100 at risk AND above $0. Side looks that
don't count as tests (too weak on the search days): parlays with e-sports or tennis legs, sales 21:00-24:00 UTC,
2-leg parlays with exactly one leg already playing, and the "legs moved after the sale" check (`after` lines only
exist from 25 Nov).

## Written down 7 Dec 2026 (before the days it is scored on)

Rule P6: `combo_legs36` (3-6 legs, no same-game legs, legs x 1.05, our quote cheapest) but skip sales where the
winning pro's price is 20%+ above our quote (`price / (fair x 1.05) - 1 >= 0.20`). Found by looking on 3-7 Dec
(-$2.12 per $100 on 525 skipped sales). Score ONCE on 21 Dec, on sales from 8 Dec 00:00 UTC whose last game started
12 h+ before the results were read (`combolosses.load()`). Pass: P6 ahead of plain legs36 per $100 at risk AND the
skipped sales below $0. Otherwise drop it.
