# Can the combo house cancel a stale quote in time? (14 Dec 2026)

Jan, 14 Dec: "Could we cancel? Explore deeply." Tool: `python3 combolosses.py cancel` (after
`python3 store.py pull bt_cache/cmbq`; refresh first with probe `cl_fetch`). Data: every sold Polymarket combo
3-13 Dec that has the listener's leg price path (65,869 sales), counted fairly (12 h after the last game started).

## Short answer

- **Cancelling while the buyer decides: most likely NOT allowed.** Polymarket's docs say a quote can be cancelled
  "before it is selected", and the cancel call's example error is "competition window closed". The quote race lasts
  400 ms. After that our quote is the one shown to the buyer, and a cancel is probably refused. Cancelling inside the
  400 ms race changes nothing (+$0.03 per $100 on 3-6 legs): legs almost never move that fast.
  (The 3 Dec and 7 Dec notes said "any quoter may cancel before the buyer accepts". That reading was too hopeful.)
- **The real tool is "last look".** After the buyer says yes, a maker with last look gets 1 second to confirm or
  decline. Polymarket gives it to makers with about $2,500 of combo sales and a contact at Polymarket (request
  form). Decline more than 15 of 100 picked quotes in an hour and you are paused for a few minutes.
- **With last look, 3-6 legs looks better:** +$0.78 -> about +$1.34 per $100, both halves ahead. Main (2-4 legs)
  stays weak: -$0.82 -> +$0.19, second half behind. Exam: "Ahead, but could be luck" for both.
- **Without last look**, the only lever is pricing: don't quote when a game is already playing. 3-6 legs then
  makes +$1.92 per $100 but sells only a third as much (about $5.50 a day at $1 a parlay against $6.59), second half
  +$0.76. That one needs no permission from anyone. Found by looking.

## The timing

The listener hears each sale's execution time. It comes 5.5 s to 18 s after the request (middle 11 s).
The steps are: 0.4 s quote race, up to 10 s for the buyer (one docs page says 5 s), then the trade is carried
out. The sharp floor (5.5 s) and ceiling (18 s) say execution takes about 5 to 8 s after the buyer's yes.
So the buyer's yes sits 3 to 8 s before the time we hear. We don't know it exactly, so every row shows 3, 5 and 8 s.

The listener reads each leg's price about every 3.3 s. A real house would watch live prices. The "fast watcher"
line below is the hopeful version (each move counted right after the read before it).

## Results, dollars at $1 a parlay, every sale taken, 11 days

3-6 legs (`combo_legs36` rule), 9,277 sales:

| Version | Kept | Dollars | A day | Per $100 | Halves |
|---|---|---|---|---|---|
| As it ran | 9,277 | +$72.52 | +$6.59 | +$0.78 | +$1.60 / -$0.03 |
| Cancel inside the 400 ms race (allowed) | 9,197 | +$74.17 | +$6.74 | +$0.81 | +$1.60 / +$0.01 |
| Cancel while buyer decides, yes 3 s before (probably not allowed) | 8,690 | +$133.81 | +$12.16 | +$1.54 | +$1.80 / +$1.28 |
| same, 5 s | 8,855 | +$108.94 | +$9.90 | +$1.23 | +$1.55 / +$0.91 |
| same, 8 s | 9,046 | +$75.28 | +$6.84 | +$0.83 | +$1.30 / +$0.36 |
| Last look, yes 3 s before, 15-in-100 cap | 8,716 | +$133.24 | +$12.11 | +$1.53 | +$2.08 / +$0.98 |
| Last look, 5 s | 8,826 | +$118.22 | +$10.75 | +$1.34 | +$1.83 / +$0.85 |
| Last look, 8 s | 9,011 | +$90.60 | +$8.24 | +$1.01 | +$1.55 / +$0.46 |
| Last look 5 s, fast watcher | 8,607 | +$144.38 | +$13.13 | +$1.68 | |
| No quote once a game is playing | 3,163 | +$60.58 | +$5.51 | +$1.92 | +$3.07 / +$0.76 |

Main (2-4 legs), 9,005 sales: as it ran -$73.41 (-$0.82 per $100); last look 5 s +$15.46 (+$0.19, halves +$1.81 /
-$1.33); fast watcher +$61.27 (+$0.76); pre-game only +$30.59 (+$1.19, halves +$4.09 / -$1.71). The 2-leg
parlays lose even with last look (-$1.27 per $100).

Day by day, 3-6 legs with last look (5 s): -$30.6, +$15.7, +$62.8, +$35.0, -$4.0, +$22.8, +$16.9, +$2.7,
+$12.0, -$8.5, -$6.6. One day (5 Dec) brings half the profit; without it about $5.50 a day.

## Are the declined sales really the bad ones?

Yes. Of 505 sales that last look would decline (3-6 legs), the buyer's parlay came in 138 times (27 in 100),
against 9 or 10 in 100 for the sales kept. Read one by one they are what you'd expect: soccer "will X win"
legs where a goal had just gone in (our 28c parlay was worth 45c a few seconds later).

## Exam

- 3-6 legs with last look (5 s): +$1.34 per $100 on 8,826 sales, but only 11 days, so the exam counts 11 bets.
  Luck range -$0.06 to +$2.74, both halves ahead, worst case per $100 -$36.50: **Ahead, but could be luck.**
- Main with last look (5 s): +$0.19, luck range -$1.63 to +$2.00, second half behind: **Ahead, but could be luck.**

## Ceiling (rough guess)

- Best average day: about $10 at $1 a parlay with last look, taking every 3-6 leg sale (about $5.50 without the
  one big day). A $300 pot takes about half, so about $3-5 a day.
- Money needed: about $750-900 to take every sale at $1 (about 750 parlays open at once).
- Where it stops growing: unknown; we can fill part of a ticket, so maybe $5 a parlay before the pros react.
- Bad day: about -$30 at $1 a parlay (3 Dec), with or without last look.

## What it would take

1. Quote-sending code (not built): signed quotes within 400 ms, Polymarket keys on Jan's box, a watcher on every
   leg's live price, a 1-second confirm/decline answer.
2. About $2,500 of combo sales WITHOUT last look first. At $1 a parlay a sale is about $1.20, so roughly 2,000
   parlays, 3-4 days. On paper that stretch is about +$0.78 per $100 for 3-6 legs, so maybe -$30 to +$30.
3. Polymarket says yes to last look (form + contact). Not guaranteed.
4. Sweden legal check (Jan).

Before any of that, a free step: a paper card for "3-6 legs, last look at 5 s" would show this score every day.
The pull card (`combo_pulled`) already shows the main rule's version at 1.5 s, which is too hopeful on timing.
