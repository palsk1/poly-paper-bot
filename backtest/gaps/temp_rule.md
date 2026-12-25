# Daily temperature: the rule, written before the sealed days were fetched (24 Dec 2026)

Picking dates: 28 Dec 2025 to 14 Sep 2026 (two of every three days, 174 days, 48 Kalshi daily high / low series).
Sealed dates: 15 Sep to 22 Dec 2026. Nothing about them has been downloaded except old market lists to 10 Nov, never scored here.
Known before opening: Kalshi changed the settling source to The Weather Company about 14 Aug 2026, and the rule was weaker after that
(+$1.42 per $100 at 3c gap). All sealed days are under the new source.

**Main rule (decides pass or fail).** Kalshi daily high and low temperature, every hour on the hour, local STANDARD time of the city:
- Highs: looks at 12:00 to 17:00. Lows: looks at 04:00 to 08:00 and 19:00 to 23:00. Early next day (hour 24 and later) counts as 19:00+ for lows (looks end with the market).
- Side: Yes or No whose best bid is 85c to 98.5c and whose offer is at least 4c above the bid.
- Thermometer (airport reports, counted 5 minutes after their time, 6-hour highs / lows included): the side is winning if the extreme so far stands, and still wins
  if the extreme moves 1 whole degree F further (slack 1 or more). Already settled sides and sides that still need a move: no bid.
- Bid 1c above the best bid, for up to one hour. Pulled when a new report takes the slack below 1, or 60 seconds after the offer has fallen 3c.
- $10 at most per market side. Hold to the result. Fills: only real sales into bids at our price or lower, from 30 s after the look.
**Second rule (told, does not decide).** The same at every hour from 10:00 (highs) / 04:00 (lows).

Group for luck: city + day (also shown by whole date). Bank check: $300, money back 10 hours after the local day ends, bids that don't fit are skipped.
Versions looked at before this: 75 (gap 1/2/3/4/6, bid floor 85/90/93c, hour blocks, slack 0/1/any, pull rules, side).
