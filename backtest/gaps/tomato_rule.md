# Rotten Tomatoes: rules written before results (24 Dec 2026)

Data: every settled Kalshi score market (239 series, 3,191 markets, films and TV shows, Mar 2024 to 21 Dec 2026).
Time counts from the open and from the planned read time (10:00 New York on the Monday in the rule text).
One film = one group. Doubled listings of one film count as the same film.

**Sealed dates:** films ordered by planned read time, newest third sealed. `gaps/tomato.py` `films(sealed=False)` never
returns them until the sealed run.

## Rule C (the Polymarket lean of 13 Nov, unchanged, first look on Kalshi), written before any Kalshi price was read
Buy No, once per market, at the first look where: less than a third of the market's life is gone (open to planned
end), more than 24 hours are left, and the Yes price is 50c to under 75c. Looks start 1 hour after the open, then every
6 hours (or a twelfth of its life if that is shorter, at least 1 hour).
Price seen = middle of the real bid and ask in Kalshi's hourly quote, gap at most 10c (Polymarket version used the last
trade; Kalshi has real quotes). Price paid = the real No offer (1 minus the Yes bid) plus the fee. Hold to the result.
Everything on Kalshi is fresh for this rule, so older dates are scored first; the sealed dates only if those are ahead.

Rule C was scored on the picking films (24 Dec, second helper): -$2.92 per $100 on 586 bets. Dropped, sealed films not opened for it.

## Rule W (wait on the nearly sure side), written before any sealed price was read
By the second helper. Nothing saved shows the first helper opened the sealed films (its code never returns them unless asked).
About 130 versions looked at on the 162 picking films so far (price table 72, waiting offers about 60).

Every hour, on the hour, from 24 hours to 1 hour before the planned read time, for every rung of a film or show listed 1 hour or more:
take Kalshi's hourly bid and ask known then (at most 2 hours old, gap at most 10c). On either side (Yes or No), bid 1c in front of the best
buy order when the gap is 2c or more, else join it, if that price is 90c to 98c. The bid stands from 1 minute after the look to the next look.
Bought = only contracts really sold strictly BELOW our price by someone in a hurry (never first in line). Waiting is free here.
$300 bank, all films together in time order, at most $100 a rung and $200 a film, money back 3 hours after the read. Hold to the result.
One film = one group. Scored once on the newest third (81 films). Marks a to f as in README. No counts of reviews in this rule: it is also
the no-cushion control for rule S, which is written below before the sealed films are opened.

## Counts of reviews (idea 9 itself): failed on the picking films, sealed not opened for it
Wikipedia edits give a count for 88 of 162 picking films. The chance worked out from it misses more than Kalshi's price at every hour.
Buying 5c, 10c or 20c gaps loses; the cushion bids do no better than bids with no cushion. (The Archive gave counts for one film only.)

## Rule S (films only), written before the sealed films were opened
Rule W word for word, with two changes: no TV shows (series with the RTTV terms), and looks start 36 hours before the planned read, not 24.
Found by looking: 4 of the 5 lost shows/films of the last 24 hours were TV shows, whose reviews come in a burst on the day of the premiere
(8 more points in the last day for The Rings of Power). Picking films: +$4.49 per $100 on 224 bets, 1 lost.
Versions looked at so far, all together: about 200. Rules W and S are the two that get scored on the sealed films (`gaps/tomato_final.py sealed`).
