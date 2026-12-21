# Combo house: how much money does it really need? (25 Nov 2026)

Jan: "How much would we realistically have to have minimum to get combo house to work? Feels like the only strat so
far that can bring in lots of money." Research only, no bot built. Run: `QUOTER_DIR=<folder of unpacked day files>
python3 combos.py money` (or without QUOTER_DIR to read the release `quoter-data`).

Data: the paper listener's full logging days, 17 Nov 00:00 to 22 Nov 13:00 UTC (5.5 days; it was switched off on
22 Nov when Jan put the combo house on hold). Rule `main` (2-4 legs, no two legs from one game, legs multiplied + 5%).

## The big new fact: we don't have to cover the whole ticket

Polymarket's market-maker docs ("Quote Partial Fills") let a quoter fill only part of a request. So the house can
put up $1 (or $5) on every parlay no matter how big the buyer's ticket is. The 22 Nov note ("a real house must cover
the size the buyer asks for") was wrong. That matters, because real tickets are big:

- The middle buyer spends $10; 1 in 10 spends $210 or more (the biggest: $30,000).
- To cover a whole ticket the house would put up $78 in the middle case and $1,296 or more 1 in 10 times.

## How the house money is tied up

- About 1,377 sales a day where our price was cheaper than the winning pro's. The house wins about 80 in 100.
- Typical bet for the house: put up $1, win about 19c if any leg loses, lose the $1 if every leg wins.
- Money comes back after a few hours: middle 2.9 hours, 1 in 10 over 12.6 hours, 1 in 100 over 2.6 days.
- At most 822 parlays were open at the same time.

## Result per bank (replay of the same 5.5 days, rough guide)

"Expected a month" uses the whole paper scorecard (+$1.61 per $100 at risk on 8,527 parlays, luck range +$0.07 to
+$3.14), not just these lucky-ish days.

| Bank | Per parlay | Sales taken | Real result, 5.5 days | Expected a month (luck ends) | Worst drop | Worst day |
|---|---|---|---|---|---|---|
| $300 | $1 | 3 in 4 | +$80 | about $500 ($22 to $980) | -$102 | -$36 |
| $500 | $1 | 9 in 10 | +$116 | about $610 ($26 to $1,190) | -$104 | -$39 |
| $1,000 | $1 | all | +$131 | about $660 ($29 to $1,280) | -$96 | -$31 |
| $1,000 | $2 | 9 in 10 | +$231 | about $1,200 ($52 to $2,340) | -$188 | -$57 |
| $5,000 | $5 | all | +$573 | about $3,100 ($135 to $6,050) | -$353 | -$32 |

Worst drop = the biggest fall from a high point before it recovered. At $1 a parlay it took a third of a $300 bank.

## Ceiling (rough guess)

- Most in an average day: about $20 at $1 a parlay (needs $500-1,000), about $100 at $5 (needs about $5,000).
- Money needed: about $300 to start at $1 a parlay (takes 3 sales in 4), $1,000 for every sale.
- Where it stops growing: unknown. Up to about $5-10 a parlay most tickets are bigger than our piece, so it should
  scale. Past that the pros may cut their prices once a new quoter takes their sales.
- Bad day: about -$40 at $1 a parlay, about -$200 at $5 (a whole NBA night going the buyers' way).

## What Polymarket asks of a quoter (docs.polymarket.com, "Market Makers" / "RFQ Overview", read 25 Nov)

- No approval to start: a Polymarket account, API keys (CLOB login + a "Relayer" key), a one-time set of contract
  approvals, and pUSD (Polymarket's dollar) in the wallet. No minimum size found in the docs.
- Answer every request with a signed price within 400 ms (one page says 200 ms). Our paper bot priced in time.
- The buyer then has up to 10 seconds to accept. **"Last look"** (a final second to say no if the legs moved) is only
  for makers with about $2,500 of combo volume and a contact at Polymarket. Without it, every accepted quote is binding.
- Makers that later decline more than 15 in 100 selected quotes get paused.

## Honest risks

1. **Thin lead.** +$1.61 per $100 with a low luck end of +$0.07: the paper house is ahead, but it could still be
   about $0. The first half of these 5.5 days made +$0.64 per $100, the second +$3.19. The "before kick-off only"
   side scorecard flipped to -$1.82 per $100 (2,507 parlays), and the $100 pot at $5 a parlay ended -$75.
2. **Stale quotes without last look.** The pros can say no when the legs move in the 10 seconds before the buyer
   accepts. We couldn't, so the sales we'd really get lean towards the bad ones. The paper test can't see this.
3. **A real bot is big work.** It has to sign about 8,000 quotes a day in 400 ms and never misprice. One pricing bug
   can lose the bank in minutes. Claude never touches keys, so it would run only on Jan's server with his key.
4. **Few days.** Only 5.5 full days were ever logged.
5. **The pros react.** Once we take their cheap sales, they may lower their prices too.

## Verdict

The minimum that works is about **$300 at $1 a parlay** (better $500, which takes 9 sales in 10). On paper that's
around **$500 a month**, many times more than any other strategy at the same bank, but the honest range is from about
$20 to about $1,000, and a $100 drop is normal. It is the only lead whose money grows with the bank. The careful next
step would be a real quoting bot at $1 a parlay with a hard stop (for example -$60), compared every day with the
paper listener (the listener would have to be switched back on). Jan's call; still on hold.

## Two-week check on the new box (9 Dec 2026)

Data: the listener's own box, 25 Nov to 8 Dec (`combos.py money` and `combos.py stale` on the `quoter-data` day files).
The box was silent for about 20 h on 27 Nov, 9 h on 28 Nov (box move), 7 h on 1 Dec and 6 h on 2 Dec, so this is
13.2 days of sales, not 14. **11,231 settled sales, 851 a day** (fewer than the 1,377 of 17-22 Nov, partly the gaps).
Buyer tickets: middle $10, 1 in 10 over $216. Money locked: middle 2.7 h, 1 in 10 over 11 h. At most 749 out at once.

**What a last-look pro would have refused.** After each sale the listener re-read the legs' prices (`after` lines).
1,184 sales (about 1 in 10) had a leg move against the house right after the sale. Those are the ones a pro with
"last look" would say no to.

| Group | Sales | Result at $25 a parlay | Per $100 | Verdict |
|---|---|---|---|---|
| Leg moved against us (pro refuses) | 1,184 | -$4,368 | -$14.76 | Losing |
| Leg did not move against us | 9,940 | +$4,744 | +$1.91 | Promising, needs more bets |
| No price re-read | 107 | -$1,277 | -$47.74 | Losing |

So the moved-against sales ate the whole profit and more. At $1 a parlay they cost about $175 in these 13 days.

**Money now, real pot at $1 a parlay (sales in time order, skipped when no $1 is free):**
- $300 bank: took 9,289 of 11,231, **-$53** in 13 days (about -$120 a month), worst drop $104, worst day -$27.
- $1,000 bank: took every sale, **-$63** (about -$145 a month), worst drop $142, worst day -$37.
- $1,000 at $2 a parlay: -$141. $5,000 at $5: -$321.
- The all-time scoreboard (`state/quoter.json`, 19,689 settled) is down to **+$0.43 per $100**, luck range -$0.48 to
  +$1.34, "Ahead, but could be luck". At that rate $300 at $1 would expect about $90 a month (range -$100 to +$280),
  not the $500 of 25 Nov.

**With last look (best case):** dropping the 1,184 moved-against sales leaves about +$140 in 13 days at $1 a parlay,
roughly **$300 a month on a $300-500 bank**. That is a best case: the price re-read comes a moment after the sale, so it
peeks a little ahead, and last look needs about $2,500 of combo volume plus a contact at Polymarket. Refusing 1 in 10
is under the 15 in 100 line where Polymarket pauses a maker.

**Verdict (9 Dec):** without last look the plain house is about break-even to losing now: don't put money in it.
With last look it could make a few hundred dollars a month, but only a real quoter with Polymarket's OK could check that.
Real money stays off.

**3-6 legs (`combo_legs36`, Jan asked 9 Dec).** Its card (sold from 3 Dec, all 3-6 leg parlays) reads +$2.43 per $100 on
4,353 settled, and its real $300 pot at $1 a parlay is **+$83** after about 6 days (took 3,749 sales, skipped 1,591).
The last-look split on the 3-4 leg sales the main rule also quoted (3-8 Dec): 2,461 not moved +$1,650 at $25 a parlay
(+$2.68 per $100, "Promising, needs more bets"), 263 moved against us -$537 (-$8.17), so moved-against sales hurt far
less here. The 2-leg sales of the same days: 278 moved against us -$907, the rest +$707 minus 31 unread -$524.
So the leak sits mostly in 2-leg parlays; the 3-6 leg house is the one still making money on paper. 6 days only.
