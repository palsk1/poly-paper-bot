# Trading papers from SSRN on a $300 bank (27 Dec 2026)

Jan: "yes" to going through the research papers, slow momentum first. Research only, nothing built.
Rules were written down before any result: `backtest/ssrn_prereg.md`. Code: `outside/ssrn.py`.

## The short answer

**No. 13 rules from 10 papers, and none passes. Nothing to build.**

- **Slow momentum was real, and has faded.** On $300 it made about $58 a year in the paper's own years (1984-2009).
  After the paper came out it made about $22 a year (2010 to March 2024). That is 6 cents a day.
- **A small account's fees eat those 6 cents.** Holding the bets costs about $22 a year at a normal price-bet (CFD)
  broker. What is left is $0, with a dip of $224 on the way.
- All 11 rules on commodities, currencies and stock indices end at zero or below after those fees.
- The two fund rules made money ($8 and $17 a year more than cash), but less than simply owning US stocks ($34 and $42
  over the same years).

## Every rule, on $300

All 11 are set to swing about the same: a normal year goes $45 up or down. "Small fees" = trading cost only, close to
what a big fund pays. "$300 fees" = buy-sell gap plus the yearly holding fee a small account pays.

| Rule (paper's SSRN number) | Paper's years, small fees | After the paper, small fees | **After the paper, $300 fees** | Deepest dip | Exam |
|---|---|---|---|---|---|
| 1. Momentum, 12 months (2089463) | +$58 a year | +$22 | **$0** | $224 | Behind, but could be bad luck |
| 2. Momentum, 3 months (same) | +$46 | -$5 | **-$29** | $461 | Losing |
| 3. Momentum, 1 month (same) | +$34 | -$9 | **-$34** | $551 | Losing |
| 4. Momentum, 1+3+12 mixed (2993026) | +$46 | -$5 | **-$26** | $274 | Behind, but could be bad luck |
| 5. Momentum 3+6+12, only bets up (7670198) | +$52 | +$13 | **-$2** | $258 | Behind, but could be bad luck |
| 6. Strongest against weakest (2174501) | +$23 | +$10 | **-$17** | $350 | Losing |
| 7. Buy the 5-year losers (2174501) | +$16 | +$4 | **-$23** | $303 | Losing |
| 8. Carry, "paid for waiting" (2311574) | +$29 | +$14 | **-$14** | $284 | Behind, but could be bad luck |
| 9. Lopsidedness, commodities (2671165) | +$14 | +$11 | **-$6** | $145 | Behind, but could be bad luck |
| 10. Same calendar month (2224246) | +$14 | +$9 | **-$22** | $332 | Losing |
| 11. Turn of the month, indices (917884) | +$22 | +$2 | **-$1** | $118 | Behind, but could be bad luck |

A dip near or above $300 means the account would have been empty. Rule 5's paper is from October 2026, so it has no
fresh years of its own; "after" there means from 2010, like rule 1.

The two fund rules buy real funds with $300, no loans, 20c per $100 each way:

| Rule | Years | A year | More than cash | Deepest dip per $100 | Exam |
|---|---|---|---|---|---|
| 12. Own five funds only above their 10-month average (962461) | May 2008 to Oct 2026 | +$12 | +$8 | $15 | Ahead, but could be luck |
| *Just hold US stocks, same years* | | *+$39* | *+$34* | *$51* | |
| 13. Dual momentum, three funds (2042750) | 2012 to Oct 2026 | +$21 | +$17 | $36 | Ahead, but could be luck |
| *Just hold US stocks, same years* | | *+$46* | *+$42* | *$34* | |

Rule 12 is calmer than stocks, and that is its real use. It is not a way to make more money. US stocks were also the
best thing to own in these years, which nobody knew beforehand.

## Slow momentum, looked at closer

- **The family Jan asked for, one at a time, after the paper, with $300 fees:** commodities +$4 a year, currencies -$1,
  stock indices -$1. All zero in practice.
- **Is my rebuild right?** AQR (the authors' own firm) publishes its version. Month by month the two move closely
  together (0.80, where 1 is identical). Theirs fades the same way: $64 a year up to 2009, $18 a year since 2010.
- **The newest years:** my futures prices stop in March 2024. AQR's file runs to May 2026: about $22 a year since
  April 2024, before a small account's fees. Same picture.
- **The fee that decides it:** at about $2 a year per $100 of open bets the rule only breaks even. IG lists 3 dollars and
  Pepperstone 2.5 for indices. Capital.com's example works out to about 4. Momentum needs about $980 of open bets on a
  $300 bank, so the fee bites hard.

## Backward look: what would have won? (found by looking, so not proof)

- **A few months carry it.** The best 9 months of 171 made $252 of the $324 before the $300 fees.
- **Good years:** 2010, 2013-2015, 2021 and 2022. Bad: 2012, 2016, 2018, 2019. No pattern I could have bet on beforehand.
- **Betting up helped, betting down didn't:** +$6 a year against -$2 after $300 fees.
- **It was mostly stocks going up.** The best single market was the Nasdaq (+$30 a year). But just holding the stock
  indices, with no rule at all, made +$18 a year after the same fees. That beats every one of the 11 rules.
- **Mixing all 11 rules** doesn't rescue it: +$17 a year with small fees, -$37 with $300 fees.

## The four money lines (rough guesses)

- **Most it makes on an average day:** 6 cents on $300 before the holding fee, about $0 after it.
- **Money needed:** it grows in step with the bank, so $3,000 would make about 60 cents a day before fees, $0 after.
- **Where it stops growing:** far above anything we would put in.
- **A bad month:** about -$35. **A bad stretch:** -$224.

## Soft spots

- SSRN's full papers were not opened. The rules come from the abstracts, the ETF paper's public code and the standard
  descriptions of these well-known rules; the years each paper covers partly come from memory.
- Futures prices are from one free public collection (pysystemtrade), which holds markets still trading today. That
  makes results slightly too kind, if anything.
- Fees are today's published ones, used for all years. A fund-size trader paying less would do better than we would.
- The fund prices come from the ETF paper's own files and were not checked against a second source.
- One site has futures prices to this week, but it blocks scripts from downloading them. Not worked around.

**Verdict: dropped, no track. Don't redo.** It would be worth another look only if a place turns up where holding such
bets costs under about 50 cents a year per $100.
