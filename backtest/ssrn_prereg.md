# SSRN research papers on a $300 bank: the rules, written down before any result (27 Dec 2026)

Jan said yes to going through trading papers on SSRN, slow momentum first. Research only: no card, no bot.

**Main question:** does the paper's rule still make money in the years AFTER the paper's own data ended, and is
anything left on $300 after what a small account really pays?

Rules are taken from the papers. No settings are tuned. One version each, except where a paper itself has several.

| # | Paper (SSRN number) | Rule tested | Paper's data ends |
|---|---|---|---|
| 1 | Time Series Momentum, Moskowitz / Ooi / Pedersen (2089463) | Each market: up over the last 12 months = bet up, down = bet down. Once a month. Bet smaller on jumpy markets | 2009 |
| 2 | same, 3 months back | same | 2009 |
| 3 | same, 1 month back | same | 2009 |
| 4 | A Century of Evidence on Trend-Following, Hurst / Ooi / Pedersen (2993026) | average of 1, 3 and 12 months | 2016 |
| 5 | Time-Series Momentum in the ETF Era, Fang (7670198) | average of 3, 6 and 12 months, only bet up, never down | Oct 2026 (no fresh years: checked on futures instead) |
| 6 | Value and Momentum Everywhere, Asness / Moskowitz / Pedersen (2174501) | inside each family, up on the strongest and down on the weakest (last 12 months, skipping the newest), weights by rank | 2011 |
| 7 | same, value | up on what fell most over 5 years, down on what rose most | 2011 |
| 8 | Carry, Koijen and others (2311574) | up on the markets with the best "paid for waiting" gap between two delivery months, down on the worst | 2012 |
| 9 | Skewness of Commodity Futures Returns (2671165) | commodities: up on the fifth with the most negative lopsidedness of the last year's days, down on the most positive fifth | 2014 |
| 10 | Return Seasonalities, Keloharju and others (2224246) | commodities and indices: up on the markets that were best in this calendar month in earlier years (10 to 20 years), down on the worst | 2011 |
| 11 | Equity Returns at the Turn of the Month, McConnell / Xu (917884) | stock indices: own them only from the last trading day of a month through the third day of the next | 2005 |
| 12 | A Quantitative Approach to Tactical Asset Allocation, Faber (962461) | five funds, own each only while above its 10-month average | 2005 |
| 13 | Risk Premia Harvesting Through Dual Momentum, Antonacci (2042750) | own US or foreign stocks, whichever did best in 12 months, bonds if stocks trail cash | 2011 |

**Prices.** 1-11: daily futures prices, delivery-month changes removed, from the public pysystemtrade collection, up to
March 2024. Families: about 26 commodities, 10 currencies, 15 stock indices. Government bonds are shown on the side,
because Jan's ask was the other three. 12-13: fund prices with dividends, 2002 to Oct 2026, from the ETF paper's own
public files. Cross-check of rule 1: AQR's own monthly file (the authors' numbers), 1985 to May 2026.
Not found: free futures prices after March 2024 that scripts may fetch. So the newest 2.5 years rest on AQR's file
and the funds.

**Timing.** Decide on the last close of the month, trade at the NEXT day's close.

**Costs.** (a) the paper way: small trading cost only. (b) what a $300 account pays with price bets (CFDs):
buy-sell gap each way per $100: currencies 1c, indices 2c, gold 3c, other commodities 10c; plus a holding fee a year
per $100 of bet: 3 dollars for indices and commodities, 80 cents for currencies, gold and silver (IG's and Pepperstone's
published fees are 2.5 to 3 dollars, Capital.com about 4).

**Size.** For the $300 numbers every rule is scaled to the same bumpiness: a normal year swings about $45 either way
(15 in 100 of the bank), using only past days to set the size, total bets at most 5 times the bank.

**Passing.** All of: ahead after costs (b) in the years after the paper's data ended; ahead in both halves of those
years; exam verdict "Promising" or better with 13 tries; at least $15 a year on $300. Anything less is dropped.
Pooling the passers afterwards counts as looking.
