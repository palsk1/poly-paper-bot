# Idea 1, late sure side: the two rules (written 24 Dec 2026 before the sealed dates were scored)

By the second helper. The first helper's notes are lost; its code can score sealed dates, but nothing saved shows that it did.
Its cut dates are kept: NBA from 26 Mar 2026, men's college from 21 Feb 2026, women's college from 28 Feb 2026 to 23 Dec 2026
are sealed (a bit more than the newest third).

Shared: Kalshi winner markets. Look once a minute, at the minute's end. The score is the one known 60 seconds earlier (ESPN play by play).
Time left = game clock left in regulation, never the real close. No bets in overtime.
Cushion = lead / (swing x square root of (minutes left + 0.25)); swing = 2.0 NBA, 1.75 men's, 1.9 women's.
"Our side" is the side priced over 50c; middle gap at most 10c; the last play is at most 15 minutes old.
One side a game, up to $25 a game, held to the end. One game = one group.

**Rule W (wait).** NBA + men's + women's college together. Our side's best buy order at 85c up to under 98c, cushion 3.0 or more, 12 minutes or less left.
Bid 1c in front of the best buy order when the gap is over 1c, else join it. The bid stands 60 seconds from 3 seconds after the look.
Bought = contracts really sold into it: in front, at our price or lower; joined, only below our price. Fee: 0.0175 x p x (1-p) NBA and men's, none women's.

**Rule B (buy now).** Women's college only. Best buy order 85c up to under 98c, sell offer at most 98c, cushion 2.5 or more, 20 minutes or less left.
Buy at the sell offer seen, but only as many contracts as hurried buyers really got at that price or better in the next 60 seconds
(looks go on each minute until $25 is in). Fee 0.07 x p x (1-p).

Each is graded alone on marks a to f. Picking dates showed: W about +$1 to +$3 per $100 in every league, B +$2.02 per $100 on 1,025 games.
Versions looked at so far: about 330 (first helper's tables included).

## Added after W and B were scored, before any spread or total price was fetched

**Rule S (rule W on point spreads and total points, nothing re-chosen).** 350 games a league picked blindly (by sha1 of the game's name)
from all dates, NBA + men's + women's college. Same looks, prices, 12 minutes, bid, 60 seconds, fills, $25 a rung.
Spread: lead becomes the lead minus the line. Total: lead becomes points now + this game's points a minute so far x minutes left, minus the line.
Same swing, cushion 3.0 or more. One game = one group. Series that charge waiting orders (NBA and men's): fee counted; women's: none.
Fetched rungs: cushion between 2 and 5 on either side when 12 minutes are left (nearer rungs flip too soon to count, further ones sit at 99c+).
Only this one version is scored, on all dates at once (no sealed part needed, nothing chosen on them).

## Rule S failed (24 Dec, all: -$0.42 per $100). Added before any of the new prices below was fetched

**Rule P (rule W on point spreads only).** Found by looking inside rule S: spreads +$3.5 to +$6 per $100 in each league, totals behind.
So it is tried once on games never fetched: NBA games 351 to 1,100 and men's college games 351 to 1,200 in the same blind order. Nothing else changes.
The new games are the sealed part, the old 350 a league (with the women's 900) the picking part. Marks a to f as before. If the runs stop early, what was saved is scored.
