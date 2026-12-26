# Combo house, "what have we missed": rules written down before the check days were opened (25 Dec 2026)

Search days: parlays sold 11 Nov-10 Dec 2026. Check days: sold 11-24 Dec, counted fairly (last game started 12 h+ ago).
What had been seen of the check days before this file: only the weekly totals of the plain rules (they were bad).
The rules below were found by looking at the search days (about 60 cuts). Per $100 of our own money at risk.

House = 3-6 legs, no same game, our price = legs multiplied + 5%, we win the sale when that is under the pro's price
(this is `combo_legs36`), and also:
- **S1 (first pick): only when the buyer's ticket is $100 or more.** Search days +$6.10 (+-1.25) on 3,439 bets, ahead in
  all three stretches; with the luck of the single games taken out +$1.91 (+-0.52).
- S2 (side look): ticket $25 or more. Search days +$3.26 (+-0.80); luck taken out +$1.27 (+-0.45).
- S0 (the other side, for contrast): ticket under $10. Search days about +$1.4; luck taken out about +$0.2.

"Luck taken out" = each leg's surprise (won or lost against its price at the quote) times how much the parlay's worth
moves with that leg is subtracted. A fair single price has no surprise on average, so what is left is what the house
really earns for being the house, with far less noise.

Pass for S1: on the check days (a) ahead of plain `combo_legs36` per $100, (b) above $0 as it really paid, and (c) the
luck-taken-out number above $0. (a)+(c) without (b) = "better, but the house as a whole had bad luck", not a pass.

## Second rule, written after S1 was scored, before same-game sales on the check days were scored for us

**G1: copy the pros' price list on same-game parlays.** We never quote parlays with two legs from one game, because
"legs multiplied" is the wrong price there. But every sale's price is broadcast, so a model can learn what the pros
charge (over the legs multiplied) from kind of legs, prices, sport, time to start, ticket size and the last sale of the
same combo. Quote = the model's middle guess - 2%. Model: gradient boosted trees on all sales 11 Nov-10 Dec. Tuned on
3-10 Dec with a model that knew only 11 Nov-2 Dec: +$8.86 per $100 (+-1.69) on 6,982, luck taken out +$1.49 (+-0.94).
Pass on 11-24 Dec: above $0 as it really paid AND luck-taken-out above $0 by more than its own +-.

## The ask-only test, written before its first question (25 Dec 2026, Jan: "Ja bygg det")

`quoter/asker.py` asks real pros for a buy price and a sell price on the same parlay for about 8 days, at most 12 questions a
minute, $10 (every fourth $50). It never accepts. Read once, after 7 full days, with `asker.py score`.

- **Kept** = sell price 3 s after the buy answer, minus the buy cost, both after fees, for every ask where the first pair showed a
  gap. If the second sale is worse than the buy, that loss counts.
- **Stuck** = nobody gives a sell price after 3 s. Half the stake is counted as lost.
- **Good enough to talk about real money:** kept minus stuck is $5 a day or more on average, ahead on 5 of 7 days, and still
  ahead without the best 5 asks.
- **Drop it:** under $2 a day. In between: small, say so and let Jan decide.
- Side look, not a pass: do the gaps sit in parlays others already trade (`hot`) or also where nobody was seen (`own`)?

What it can't show: whether a pro says no at the last second when we accept (last look), or whether pros change their prices
against an account that takes them. Only small real trades would show that.
