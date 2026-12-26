# Linked crypto windows: the rule, written before the sealed dates are scored

Written 24 Dec 2026. Dates: Kalshi pairs and rungs 24 Sep-23 Dec, sealed from 24 Nov. Polymarket books from our
recorder 10 Nov-23 Dec, sealed from 9 Dec.

**Rule 1 (Polymarket hourly ladder priced by Kalshi's hourly ladder).**
- Markets: Polymarket "Bitcoin / Ethereum above X on <day>, <hour> ET" (settles on Binance's hourly close).
- Fair price: Kalshi's hourly "above" rungs (KXBTCD, KXETHD) that end the same second. Middle of bid and ask of the two
  rungs around X (each gap at most 12c), line between them in usual moves. X is moved by the middle Binance-Kalshi gap
  of the last 12 quarter hours. Kalshi's last read (before the Polymarket read) is moved with Binance's price by the
  second, up to 3 seconds before the Polymarket read. Nothing later is used.
- Buy Yes (or No) when fair price - offer - fee is above 5c at two looks in a row (at most 95 seconds apart), at the
  offer of the second look, 2c-98c, 5+ shares on offer, 1 minute or more left, 1 hour or less in practice (Kalshi's
  ladder opens then). One bet per market and side. At most $20 and at most the shares on that first price. Hold.
- Linked bets: everything that ends at the same second is one bet in the exam.
- Scored on Polymarket's own results.

Honest notes before scoring: an earlier, cruder check of offers on this ladder (fair price from Binance's swings alone)
was looked at for 9-17 Dec before this rule existed; it showed about $0 there. This rule itself has not been scored on
any day after 8 Dec. On the picking dates it made +$30.81 per $100 on 177 bets, but half came from five hours, and
about 200 versions were looked at.

**Test (a), sure pairs on Kalshi, has no settings to choose**, so it was counted on all recorder dates at once.

**Pinned by the second helper before opening the sealed dates (24 Dec, about 08:55 UTC).** The first helper's scoring script
was never saved, so Rule 1 was coded again from the words above (`gaps/linked_r1.py`). On the picking dates it gives
+$32.29 per $100 on 159 bets (the first helper noted +$30.81 on 177), so it is the same rule or very near it. Settings left
open by the words: fair price with Binance 3 seconds old; fee 0.07 x p x (1-p) a share (the dearer, older fee; the site
lists 0.01 today, shown beside it only). Warning already seen on the picking dates: buying one look (a minute) later
leaves +$2.65 per $100, and without the best five hours the rule is behind (-$19). Sealed dates scored once with this.
