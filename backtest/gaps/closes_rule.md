# Idea 3, closing-price ladders: the two rules (written 24 Dec 2026 before the sealed dates were scored)

By the second helper. The first helper's scripts read sealed dates only with a switch, and nothing saved shows it was used. Its quotes were
100 times too small, so its bid tables cannot have worked. They were fetched again. Its cut is kept: closes from 26 Oct 2026 are sealed
(about 40 of 160 days, a bit under a third, because 13-25 Oct had already been looked at). Nothing from 26 Oct on has been printed by me.

Markets: Kalshi's five daily ladders that settle on the 5 PM New York price: gold, silver, copper, Brent oil, natural gas
(KXGOLDD, KXSILVERD, KXCOPPERD, KXBRENTD, KXNATGASD). Waiting orders are free, buying now costs the usual fee.

Look once a minute from 60 to 6 minutes before the close. Only the ladder's own prices are used:
- price now = where the ladder's middle price crosses 50c (rungs with a gap of 15c or less, 3 or more rungs);
- usual move = size of its 5-minute changes over the last hour (6 or more of them), brought to one minute;
- cushion = distance from the price now to the rung / (usual move x square root of minutes left).

Take a rung when its likely side (over 50c) has a best buy order of 80c to 96c, a sell offer of 99c or less, and a cushion of 2.0 or more.
Up to $25 a rung, one side, held to the end. One bank of $300 a day over all five: money in bets and in standing bids counts, cheapest rung first.
One day = one group for everything together.

**Rule W (wait).** Bid 1c in front when the gap is over 1c, else join. Stands from 3 to 60 seconds after the look. Bought = contracts really
sold into it: in front, at our price or lower; joined, only below our price.
**Rule B (buy now).** Buy at the sell offer seen, but only as many as hurried buyers really got at that price or better in the next 60 seconds. Fee 0.07 x p x (1-p).

Each is graded alone on marks a to f. Picking dates (24 Mar to 25 Oct, 121 days): W +$6.69 per $100 (+$5.38 to +$8.00), B +$3.71 (+$2.99 to +$4.43).
The cushion was chosen on silver, copper, Brent and gas; gold was first scored afterwards. Versions looked at so far: about 150.
Not part of the rules, sealed dates untouched: weekly ladders, WTI daily (settles 14:30 New York). Failed on picking dates: stock index ladders.
