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
