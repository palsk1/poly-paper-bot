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
