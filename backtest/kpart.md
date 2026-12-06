# Should the bot cancel the rest of a bid after part of it is bought? (6 Dec 2026, `kpart.py`)

Jan, 6 Dec: "Would there be risk having that 50 left or should the bot cancel the rest of the order after it got partially filled? Just planning for the future as it's going well." Research only. Nothing on the real bot was changed.

## In short: leave the bid alone

1. **Losing bids are bought fast, in one gulp.** All 5 of the real bot's losing bids would have been bought in full at every size up to $400, and almost all of it within 15 seconds of the first contract. At $100 a bid: 365 contracts in the first 5 seconds, 141 in seconds 5 to 15, none later. So there is rarely a "rest" left to save.
2. **The late contracts are the good ones.** At $100 a bid, about 7,400 contracts were bought more than 15 seconds after the bid's first one. Not one of them was on a losing bid. They made about $0.85 per $100, against $0.54 for the contracts bought in the first 5 seconds.
3. **So every cancel rule makes less money, or the same.** At $100 a bid: leaving it made about $76.56 a day in this replay; cancelling the rest 15 seconds after the first fill made $71.95; 30 seconds after, $74.04. At $20 a bid (today's cap) the difference is cents: $15.77 against $15.54. The worst single bid is the same either way: the whole bid.
4. **The real unfairness is somewhere else, and cancelling doesn't fix it.** A winning bid gets about 70 of every 100 contracts it asks for. A losing bid gets 100 of 100. That was already known (27 Nov, `backtest/kreal.md`). It happens in the first seconds, when the coin turns and sellers dump. The bot looks once every 12 to 15 seconds, so it can't pull the bid in time. What protects the account is the bid size, the $20 cap and the "pause after 2 lost bids" rule.

**How sure:** not very. 13.9 days, 3,059 real bids, and only 5 losing ones. The looser paper rules (13 to 38 losing bids) say the same thing up to $200 a bid; at $400 one cancel setting looks better on them and the neighbouring settings look worse, which is what luck looks like. Worth one more look when the bid passes about $100, because part fills only become common there (1 winning bid in 22 keeps filling later at $20, 1 in 7 at $100).

**The dollar-a-day numbers are the kind end.** They rebuild bigger bids from Kalshi's list of real trades. They can't know how other traders would react to a big bid standing in front. Use them to compare rules with each other, not as a forecast.

## The four numbers for "cancel the rest" (rough guess)

- Most it can make in an average day: nothing. It costs about $0.20 a day at $20 bids and $2 to $5 a day at $100 bids.
- Money needed: none.
- Where it stops growing: it never starts.
- A bad day: the same as today, one whole bid lost, because losing bids fill before any cancel can land.

## How it was done

- Only *when* and *at what price* the real bot bid is taken from its notebook (private repo). Its own fills can't answer the question: at $5 to $9 a bid nearly everything fills in one go.
- For each bid, Kalshi's whole list of trades in that window is read again, trade by trade: a contract sold at our price counts once the line that stood in front of us is used up; a contract sold below our price counts right away. That gives the second each contract of a $20 to $400 bid would have been bought.
- Check at the bot's real sizes: the method and Kalshi agree on "bought or not" for 2,892 of 3,059 bids, and on contracts: 11,009 really bought, the method says 10,935.
- **Bug found on the way:** the stored trade lists (`kfirst.py fetch`) were empty for the busiest windows: two thirds of Bitcoin's and 4 of the real bot's 5 losing windows. A failed read was saved as "no trades". Fixed and downloaded again on 6 Dec; the 3 Dec "bid sooner" test used the holed lists and was run again (see `backtest/kfirst.md`).
- No exam line in the ledger: this is a settings check on the real rule, not a new lead.

<!-- tables -->

Trade lists on hand: 9,730 windows, 22 Nov to 6 Dec.

Check of the method at the bot's real bid sizes: it agrees with Kalshi on 'bought or not' for 2892 of 3059 bids; contracts really bought 11,009, the method says 10,935.

### The real bot's own bids (cushion 2.3), rebuilt at bigger sizes: 3059 bids over 13.9 days, 5 on the losing side

**How the bid fills.** "In one go" = everything it ever got came within 5 seconds of the first contract.

| Bid size | Winners: got nothing | Winners: in one go | Winners: kept filling later | Winners got | Losers: in one go | Losers: kept filling later | Losers got |
|---|---|---|---|---|---|---|---|
| $20 | 849 | 2106 | 99 | 72 in 100 | 4 | 1 | 100 in 100 |
| $50 | 849 | 1997 | 208 | 71 in 100 | 4 | 1 | 100 in 100 |
| $100 | 849 | 1882 | 323 | 70 in 100 | 3 | 2 | 100 in 100 |
| $200 | 849 | 1666 | 539 | 69 in 100 | 3 | 2 | 100 in 100 |
| $400 | 849 | 1375 | 830 | 66 in 100 | 2 | 3 | 100 in 100 |

**Do late contracts lose more?** Every contract by how long after the bid's first fill it was bought. "Per $100" = what $100 of such contracts made.

| Bid size | First 5 s: contracts (on losing bids), per $100 | 5-15 s: contracts (on losing bids), per $100 | 15-60 s: contracts (on losing bids), per $100 | Later: contracts (on losing bids), per $100 |
|---|---|---|---|---|
| $20 | 42,744 (84), +$0.53 | 701 (16), -$1.60 | 330 (0), +$0.78 | 77 (0), +$0.93 |
| $50 | 103,239 (205), +$0.53 | 3,441 (47), -$0.59 | 1,760 (0), +$0.85 | 404 (0), +$0.89 |
| $100 | 196,952 (365), +$0.54 | 11,020 (141), -$0.46 | 6,232 (0), +$0.88 | 1,176 (0), +$0.83 |
| $200 | 363,173 (668), +$0.53 | 33,838 (346), -$0.21 | 21,503 (0), +$0.87 | 3,369 (0), +$0.83 |
| $400 | 628,410 (1,164), +$0.52 | 102,372 (733), +$0.08 | 69,076 (133), +$0.65 | 12,616 (0), +$0.90 |

**Money made a day, by rule.** "Leave it" is what the bot does today.

| Rule | $20 bids | $50 bids | $100 bids | $200 bids | $400 bids |
|---|---|---|---|---|---|
| Leave it | +$15.77 (worst bid -$19.96) | +$38.92 (worst bid -$49.93) | +$76.56 (worst bid -$99.99) | +$147.97 (worst bid -$199.98) | +$279.10 (worst bid -$399.96) |
| Cancel the rest at the first fill (not doable: a look takes up to 12 s) | +$13.85 (worst bid -$19.96) | +$29.10 (worst bid -$49.93) | +$52.68 (worst bid -$99.80) | +$86.84 (worst bid -$199.19) | +$134.16 (worst bid -$399.37) |
| Cancel the rest 5 s after the first fill | +$16.34 (worst bid -$19.96) | +$39.06 (worst bid -$49.93) | +$75.56 (worst bid -$99.86) | +$137.62 (worst bid -$199.72) | +$233.21 (worst bid -$399.43) |
| Cancel the rest 15 s after the first fill | +$15.54 (worst bid -$19.96) | +$37.60 (worst bid -$49.93) | +$71.95 (worst bid -$99.99) | +$132.60 (worst bid -$199.98) | +$238.81 (worst bid -$399.96) |
| Cancel the rest 30 s after the first fill | +$15.65 (worst bid -$19.96) | +$38.17 (worst bid -$49.93) | +$74.04 (worst bid -$99.99) | +$140.39 (worst bid -$199.98) | +$262.94 (worst bid -$399.96) |
| Cancel the rest 60 s after the first fill | +$15.72 (worst bid -$19.96) | +$38.66 (worst bid -$49.93) | +$75.85 (worst bid -$99.99) | +$145.98 (worst bid -$199.98) | +$271.02 (worst bid -$399.96) |
| Cancel what's left 30 s before the end | +$15.73 (worst bid -$19.96) | +$38.80 (worst bid -$49.93) | +$76.32 (worst bid -$99.99) | +$147.50 (worst bid -$199.98) | +$278.14 (worst bid -$399.96) |
| Cancel what's left 60 s before the end | +$15.59 (worst bid -$19.96) | +$38.45 (worst bid -$49.93) | +$75.62 (worst bid -$99.99) | +$146.13 (worst bid -$199.98) | +$275.23 (worst bid -$399.96) |
| Never take more than half the bid | +$7.92 (worst bid -$9.98) | +$19.69 (worst bid -$24.96) | +$39.05 (worst bid -$49.99) | +$76.80 (worst bid -$99.99) | +$148.12 (worst bid -$199.98) |

**Every losing bid, one by one** (contracts bought by seconds after the bid's first fill).

| Window | Price | Bid size | Wanted | First 5 s | 5-15 s | 15-60 s | Later | Never bought |
|---|---|---|---|---|---|---|---|---|
| KXHYPE15M-26NOV221615-15 | 96c | $20 | 20 | 4 | 16 | 0 | 0 | -0 |
| KXHYPE15M-26NOV221615-15 | 96c | $100 | 103 | 4 | 99 | 0 | 0 | 0 |
| KXHYPE15M-26NOV221615-15 | 96c | $400 | 415 | 4 | 278 | 133 | 0 | 0 |
| KXHYPE15M-26NOV221630-30 | 99c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV221630-30 | 99c | $100 | 101 | 59 | 42 | 0 | 0 | 0 |
| KXHYPE15M-26NOV221630-30 | 99c | $400 | 404 | 59 | 345 | 0 | 0 | 0 |
| KXDOGE15M-26NOV230315-15 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26NOV230315-15 | 98c | $100 | 102 | 102 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26NOV230315-15 | 98c | $400 | 408 | 408 | 0 | 0 | 0 | -0 |
| KXETH15M-26NOV250700-00 | 100c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXETH15M-26NOV250700-00 | 100c | $100 | 100 | 100 | 0 | 0 | 0 | 0 |
| KXETH15M-26NOV250700-00 | 100c | $400 | 400 | 290 | 110 | 0 | 0 | 0 |
| KXBTC15M-26DEC030945-45 | 99c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030945-45 | 99c | $100 | 100 | 100 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030945-45 | 99c | $400 | 403 | 403 | 0 | 0 | 0 | 0 |

### Paper track kc_maker_safe_usd (the real bot's paper twin; only bids that got bought on paper): 948 bids over 14.5 days, 2 on the losing side

**How the bid fills.** "In one go" = everything it ever got came within 5 seconds of the first contract.

| Bid size | Winners: got nothing | Winners: in one go | Winners: kept filling later | Winners got | Losers: in one go | Losers: kept filling later | Losers got |
|---|---|---|---|---|---|---|---|
| $20 | 0 | 915 | 31 | 99 in 100 | 2 | 0 | 100 in 100 |
| $50 | 0 | 889 | 57 | 98 in 100 | 2 | 0 | 100 in 100 |
| $100 | 0 | 835 | 111 | 97 in 100 | 2 | 0 | 100 in 100 |
| $200 | 0 | 776 | 170 | 95 in 100 | 2 | 0 | 100 in 100 |
| $400 | 0 | 679 | 267 | 92 in 100 | 2 | 0 | 100 in 100 |

**Do late contracts lose more?** Every contract by how long after the bid's first fill it was bought. "Per $100" = what $100 of such contracts made.

| Bid size | First 5 s: contracts (on losing bids), per $100 | 5-15 s: contracts (on losing bids), per $100 | 15-60 s: contracts (on losing bids), per $100 | Later: contracts (on losing bids), per $100 |
|---|---|---|---|---|
| $20 | 18,439 (40), +$0.28 | 211 (0), +$0.51 | 114 (0), +$0.59 | 7 (0), +$1.42 |
| $50 | 45,096 (100), +$0.27 | 937 (0), +$0.46 | 497 (0), +$0.60 | 60 (0), +$1.23 |
| $100 | 86,672 (201), +$0.26 | 3,478 (0), +$0.48 | 1,755 (0), +$0.59 | 166 (0), +$1.17 |
| $200 | 161,893 (403), +$0.23 | 11,778 (0), +$0.54 | 6,183 (0), +$0.67 | 518 (0), +$0.93 |
| $400 | 291,512 (807), +$0.19 | 35,590 (0), +$0.55 | 20,765 (0), +$0.65 | 1,609 (0), +$1.03 |

**Money made a day, by rule.** "Leave it" is what the bot does today.

| Rule | $20 bids | $50 bids | $100 bids | $200 bids | $400 bids |
|---|---|---|---|---|---|
| Leave it | +$3.66 (worst bid -$19.94) | +$9.02 (worst bid -$49.85) | +$17.53 (worst bid -$99.70) | +$33.43 (worst bid -$199.95) | +$62.52 (worst bid -$399.91) |
| Cancel the rest at the first fill (not doable: a look takes up to 12 s) | +$2.94 (worst bid -$19.94) | +$5.85 (worst bid -$49.85) | +$9.94 (worst bid -$99.48) | +$17.17 (worst bid -$199.95) | +$22.89 (worst bid -$399.91) |
| Cancel the rest 5 s after the first fill | +$3.54 (worst bid -$19.94) | +$8.47 (worst bid -$49.85) | +$15.53 (worst bid -$99.70) | +$25.87 (worst bid -$199.95) | +$38.83 (worst bid -$399.91) |
| Cancel the rest 15 s after the first fill | +$3.61 (worst bid -$19.94) | +$8.76 (worst bid -$49.85) | +$16.69 (worst bid -$99.70) | +$30.25 (worst bid -$199.95) | +$52.22 (worst bid -$399.91) |
| Cancel the rest 30 s after the first fill | +$3.65 (worst bid -$19.94) | +$8.92 (worst bid -$49.85) | +$17.21 (worst bid -$99.70) | +$31.89 (worst bid -$199.95) | +$57.49 (worst bid -$399.91) |
| Cancel the rest 60 s after the first fill | +$3.66 (worst bid -$19.94) | +$8.97 (worst bid -$49.85) | +$17.40 (worst bid -$99.70) | +$33.10 (worst bid -$199.95) | +$61.40 (worst bid -$399.91) |
| Cancel what's left 30 s before the end | +$3.66 (worst bid -$19.94) | +$9.00 (worst bid -$49.85) | +$17.50 (worst bid -$99.70) | +$33.37 (worst bid -$199.95) | +$62.41 (worst bid -$399.91) |
| Cancel what's left 60 s before the end | +$3.63 (worst bid -$19.94) | +$8.92 (worst bid -$49.85) | +$17.32 (worst bid -$99.70) | +$32.98 (worst bid -$199.95) | +$61.53 (worst bid -$399.91) |
| Never take more than half the bid | +$1.84 (worst bid -$9.97) | +$4.58 (worst bid -$24.93) | +$9.02 (worst bid -$49.85) | +$17.56 (worst bid -$99.98) | +$33.46 (worst bid -$199.95) |

**Every losing bid, one by one** (contracts bought by seconds after the bid's first fill).

| Window | Price | Bid size | Wanted | First 5 s | 5-15 s | 15-60 s | Later | Never bought |
|---|---|---|---|---|---|---|---|---|
| KXHYPE15M-26NOV221615-15 | 100c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV221615-15 | 100c | $100 | 100 | 100 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV221615-15 | 100c | $400 | 401 | 401 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030945-45 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030945-45 | 98c | $100 | 101 | 101 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030945-45 | 98c | $400 | 406 | 406 | 0 | 0 | 0 | 0 |

### Paper track kc_maker_safe (cushion 2.0 on Binance only, a bit looser than the real rule; only bids that got bought on paper): 1556 bids over 14.5 days, 8 on the losing side

**How the bid fills.** "In one go" = everything it ever got came within 5 seconds of the first contract.

| Bid size | Winners: got nothing | Winners: in one go | Winners: kept filling later | Winners got | Losers: in one go | Losers: kept filling later | Losers got |
|---|---|---|---|---|---|---|---|
| $20 | 0 | 1496 | 52 | 99 in 100 | 8 | 0 | 100 in 100 |
| $50 | 0 | 1442 | 106 | 98 in 100 | 7 | 1 | 100 in 100 |
| $100 | 0 | 1351 | 197 | 97 in 100 | 7 | 1 | 100 in 100 |
| $200 | 0 | 1234 | 314 | 94 in 100 | 5 | 3 | 100 in 100 |
| $400 | 0 | 1061 | 487 | 90 in 100 | 5 | 3 | 100 in 100 |

**Do late contracts lose more?** Every contract by how long after the bid's first fill it was bought. "Per $100" = what $100 of such contracts made.

| Bid size | First 5 s: contracts (on losing bids), per $100 | 5-15 s: contracts (on losing bids), per $100 | 15-60 s: contracts (on losing bids), per $100 | Later: contracts (on losing bids), per $100 |
|---|---|---|---|---|
| $20 | 30,173 (160), +$0.49 | 409 (0), +$1.15 | 136 (0), +$0.80 | 20 (0), +$2.82 |
| $50 | 73,716 (403), +$0.48 | 1,902 (1), +$1.19 | 697 (0), +$1.01 | 124 (0), +$2.23 |
| $100 | 141,348 (758), +$0.48 | 6,848 (53), +$0.50 | 2,615 (0), +$1.16 | 444 (0), +$2.44 |
| $200 | 261,520 (1,427), +$0.44 | 22,426 (72), +$0.96 | 9,804 (127), -$0.06 | 1,553 (0), +$2.33 |
| $400 | 461,709 (2,440), +$0.42 | 65,468 (171), +$0.94 | 36,994 (644), -$0.38 | 4,375 (0), +$2.28 |

**Money made a day, by rule.** "Leave it" is what the bot does today.

| Rule | $20 bids | $50 bids | $100 bids | $200 bids | $400 bids |
|---|---|---|---|---|---|
| Leave it | +$10.59 (worst bid -$19.94) | +$26.18 (worst bid -$49.92) | +$50.91 (worst bid -$99.84) | +$94.91 (worst bid -$199.95) | +$171.57 (worst bid -$399.91) |
| Cancel the rest at the first fill (not doable: a look takes up to 12 s) | +$7.16 (worst bid -$19.94) | +$16.27 (worst bid -$49.85) | +$25.28 (worst bid -$99.48) | +$37.72 (worst bid -$199.95) | +$37.94 (worst bid -$399.91) |
| Cancel the rest 5 s after the first fill | +$10.16 (worst bid -$19.94) | +$23.98 (worst bid -$49.88) | +$45.81 (worst bid -$99.76) | +$78.19 (worst bid -$199.95) | +$132.81 (worst bid -$399.91) |
| Cancel the rest 15 s after the first fill | +$10.48 (worst bid -$19.94) | +$25.52 (worst bid -$49.92) | +$48.11 (worst bid -$99.84) | +$92.89 (worst bid -$199.95) | +$174.54 (worst bid -$399.91) |
| Cancel the rest 30 s after the first fill | +$10.54 (worst bid -$19.94) | +$25.86 (worst bid -$49.92) | +$49.30 (worst bid -$99.84) | +$89.05 (worst bid -$199.95) | +$155.04 (worst bid -$399.91) |
| Cancel the rest 60 s after the first fill | +$10.55 (worst bid -$19.94) | +$26.00 (worst bid -$49.92) | +$50.18 (worst bid -$99.84) | +$92.48 (worst bid -$199.95) | +$164.87 (worst bid -$399.91) |
| Cancel what's left 30 s before the end | +$10.59 (worst bid -$19.94) | +$26.17 (worst bid -$49.92) | +$50.88 (worst bid -$99.84) | +$94.81 (worst bid -$199.95) | +$171.00 (worst bid -$399.91) |
| Cancel what's left 60 s before the end | +$9.96 (worst bid -$19.94) | +$24.58 (worst bid -$49.92) | +$47.60 (worst bid -$99.84) | +$88.45 (worst bid -$199.95) | +$158.59 (worst bid -$399.91) |
| Never take more than half the bid | +$5.34 (worst bid -$9.97) | +$13.32 (worst bid -$24.96) | +$26.30 (worst bid -$49.92) | +$51.01 (worst bid -$99.98) | +$95.03 (worst bid -$199.95) |

**Every losing bid, one by one** (contracts bought by seconds after the bid's first fill).

| Window | Price | Bid size | Wanted | First 5 s | 5-15 s | 15-60 s | Later | Never bought |
|---|---|---|---|---|---|---|---|---|
| KXHYPE15M-26NOV221615-15 | 100c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV221615-15 | 100c | $100 | 100 | 100 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV221615-15 | 100c | $400 | 401 | 401 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV221630-30 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV221630-30 | 98c | $100 | 101 | 101 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV221630-30 | 98c | $400 | 407 | 176 | 0 | 231 | 0 | -0 |
| KXETH15M-26NOV250700-00 | 99c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXETH15M-26NOV250700-00 | 99c | $100 | 101 | 101 | 0 | 0 | 0 | 0 |
| KXETH15M-26NOV250700-00 | 99c | $400 | 405 | 405 | 0 | 0 | 0 | 0 |
| KXBTC15M-26NOV292100-00 | 97c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXBTC15M-26NOV292100-00 | 97c | $100 | 102 | 102 | 0 | 0 | 0 | 0 |
| KXBTC15M-26NOV292100-00 | 97c | $400 | 410 | 410 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV300800-00 | 99c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV300800-00 | 99c | $100 | 100 | 100 | 0 | 0 | 0 | -0 |
| KXHYPE15M-26NOV300800-00 | 99c | $400 | 402 | 402 | 0 | 0 | 0 | -0 |
| KXHYPE15M-26DEC010000-00 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | -0 |
| KXHYPE15M-26DEC010000-00 | 98c | $100 | 102 | 102 | 0 | 0 | 0 | -0 |
| KXHYPE15M-26DEC010000-00 | 98c | $400 | 408 | 189 | 114 | 105 | 0 | -0 |
| KXDOGE15M-26DEC020730-30 | 96c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26DEC020730-30 | 96c | $100 | 104 | 51 | 53 | 0 | 0 | 0 |
| KXDOGE15M-26DEC020730-30 | 96c | $400 | 416 | 51 | 57 | 308 | 0 | 0 |
| KXBTC15M-26DEC030945-45 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030945-45 | 98c | $100 | 101 | 101 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030945-45 | 98c | $400 | 406 | 406 | 0 | 0 | 0 | 0 |

### Paper track kc_maker_mid (cushion 1.5, the lower bar; only bids that got bought on paper): 1506 bids over 9.7 days, 13 on the losing side

**How the bid fills.** "In one go" = everything it ever got came within 5 seconds of the first contract.

| Bid size | Winners: got nothing | Winners: in one go | Winners: kept filling later | Winners got | Losers: in one go | Losers: kept filling later | Losers got |
|---|---|---|---|---|---|---|---|
| $20 | 0 | 1443 | 50 | 99 in 100 | 13 | 0 | 100 in 100 |
| $50 | 0 | 1396 | 97 | 98 in 100 | 12 | 1 | 100 in 100 |
| $100 | 0 | 1311 | 182 | 96 in 100 | 12 | 1 | 100 in 100 |
| $200 | 0 | 1192 | 301 | 94 in 100 | 9 | 4 | 100 in 100 |
| $400 | 0 | 1012 | 481 | 90 in 100 | 7 | 6 | 100 in 100 |

**Do late contracts lose more?** Every contract by how long after the bid's first fill it was bought. "Per $100" = what $100 of such contracts made.

| Bid size | First 5 s: contracts (on losing bids), per $100 | 5-15 s: contracts (on losing bids), per $100 | 15-60 s: contracts (on losing bids), per $100 | Later: contracts (on losing bids), per $100 |
|---|---|---|---|---|
| $20 | 29,350 (261), +$0.11 | 377 (0), +$1.12 | 122 (0), +$1.15 | 20 (0), +$2.82 |
| $50 | 71,501 (641), +$0.10 | 1,817 (0), +$1.26 | 764 (15), -$0.52 | 81 (0), +$2.60 |
| $100 | 137,099 (1,252), +$0.07 | 6,144 (0), +$1.19 | 2,685 (66), -$1.07 | 242 (0), +$2.62 |
| $200 | 252,860 (2,384), +$0.02 | 21,396 (34), +$1.03 | 9,651 (223), -$0.98 | 927 (0), +$2.30 |
| $400 | 445,643 (4,058), +$0.02 | 65,187 (241), +$0.78 | 34,370 (990), -$1.55 | 3,046 (0), +$2.09 |

**Money made a day, by rule.** "Leave it" is what the bot does today.

| Rule | $20 bids | $50 bids | $100 bids | $200 bids | $400 bids |
|---|---|---|---|---|---|
| Leave it | +$3.88 (worst bid -$19.95) | +$9.12 (worst bid -$49.88) | +$14.97 (worst bid -$99.99) | +$20.55 (worst bid -$200.00) | +$14.28 (worst bid -$399.99) |
| Cancel the rest at the first fill (not doable: a look takes up to 12 s) | +$2.88 (worst bid -$19.90) | +$9.44 (worst bid -$49.75) | +$13.22 (worst bid -$99.50) | +$7.97 (worst bid -$200.00) | -$38.05 (worst bid -$399.99) |
| Cancel the rest 5 s after the first fill | +$3.25 (worst bid -$19.95) | +$6.99 (worst bid -$49.88) | +$9.79 (worst bid -$99.99) | +$5.67 (worst bid -$200.00) | +$10.05 (worst bid -$399.99) |
| Cancel the rest 15 s after the first fill | +$3.68 (worst bid -$19.95) | +$9.31 (worst bid -$49.88) | +$17.24 (worst bid -$99.99) | +$28.05 (worst bid -$200.00) | +$61.93 (worst bid -$399.99) |
| Cancel the rest 30 s after the first fill | +$3.80 (worst bid -$19.95) | +$8.55 (worst bid -$49.88) | +$13.01 (worst bid -$99.99) | +$15.57 (worst bid -$200.00) | +$18.00 (worst bid -$399.99) |
| Cancel the rest 60 s after the first fill | +$3.82 (worst bid -$19.95) | +$8.91 (worst bid -$49.88) | +$14.34 (worst bid -$99.99) | +$18.41 (worst bid -$200.00) | +$7.87 (worst bid -$399.99) |
| Cancel what's left 30 s before the end | +$3.86 (worst bid -$19.95) | +$9.06 (worst bid -$49.88) | +$14.86 (worst bid -$99.99) | +$20.26 (worst bid -$200.00) | +$13.64 (worst bid -$399.99) |
| Cancel what's left 60 s before the end | +$3.70 (worst bid -$19.95) | +$8.69 (worst bid -$49.88) | +$14.11 (worst bid -$99.99) | +$18.69 (worst bid -$200.00) | +$10.33 (worst bid -$399.99) |
| Never take more than half the bid | +$2.02 (worst bid -$9.97) | +$4.93 (worst bid -$24.94) | +$9.13 (worst bid -$49.99) | +$15.03 (worst bid -$100.00) | +$20.62 (worst bid -$200.00) |

**Every losing bid, one by one** (contracts bought by seconds after the bid's first fill).

| Window | Price | Bid size | Wanted | First 5 s | 5-15 s | 15-60 s | Later | Never bought |
|---|---|---|---|---|---|---|---|---|
| KXDOGE15M-26NOV290730-30 | 99c | $20 | 20 | 20 | 0 | 0 | 0 | -0 |
| KXDOGE15M-26NOV290730-30 | 99c | $100 | 101 | 101 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26NOV290730-30 | 99c | $400 | 404 | 153 | 19 | 232 | 0 | -0 |
| KXSOL15M-26NOV290730-30 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXSOL15M-26NOV290730-30 | 98c | $100 | 102 | 36 | 0 | 66 | 0 | 0 |
| KXSOL15M-26NOV290730-30 | 98c | $400 | 409 | 36 | 0 | 373 | 0 | 0 |
| KXXRP15M-26NOV290730-30 | 97c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXXRP15M-26NOV290730-30 | 97c | $100 | 103 | 103 | 0 | 0 | 0 | 0 |
| KXXRP15M-26NOV290730-30 | 97c | $400 | 412 | 327 | 35 | 50 | 0 | 0 |
| KXSOL15M-26NOV291315-15 | 99c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXSOL15M-26NOV291315-15 | 99c | $100 | 101 | 101 | 0 | 0 | 0 | 0 |
| KXSOL15M-26NOV291315-15 | 99c | $400 | 404 | 331 | 73 | 0 | 0 | 0 |
| KXXRP15M-26NOV291315-15 | 99c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXXRP15M-26NOV291315-15 | 99c | $100 | 100 | 100 | 0 | 0 | 0 | 0 |
| KXXRP15M-26NOV291315-15 | 99c | $400 | 403 | 403 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV291330-30 | 99c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV291330-30 | 99c | $100 | 100 | 100 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV291330-30 | 99c | $400 | 402 | 402 | 0 | 0 | 0 | -0 |
| KXHYPE15M-26NOV300800-00 | 99c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV300800-00 | 99c | $100 | 100 | 100 | 0 | 0 | 0 | -0 |
| KXHYPE15M-26NOV300800-00 | 99c | $400 | 402 | 402 | 0 | 0 | 0 | -0 |
| KXHYPE15M-26DEC010000-00 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | -0 |
| KXHYPE15M-26DEC010000-00 | 98c | $100 | 102 | 102 | 0 | 0 | 0 | -0 |
| KXHYPE15M-26DEC010000-00 | 98c | $400 | 408 | 189 | 114 | 105 | 0 | -0 |
| KXBTC15M-26DEC011945-45 | 100c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC011945-45 | 100c | $100 | 100 | 100 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC011945-45 | 100c | $400 | 402 | 402 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030845-45 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030845-45 | 98c | $100 | 101 | 101 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030845-45 | 98c | $400 | 407 | 407 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030945-45 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030945-45 | 98c | $100 | 101 | 101 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030945-45 | 98c | $400 | 406 | 406 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26DEC040830-30 | 95c | $20 | 21 | 21 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26DEC040830-30 | 95c | $100 | 105 | 105 | 0 | 0 | 0 | -0 |
| KXDOGE15M-26DEC040830-30 | 95c | $400 | 421 | 421 | 0 | 0 | 0 | 0 |
| KXSOL15M-26DEC040830-30 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXSOL15M-26DEC040830-30 | 98c | $100 | 102 | 102 | 0 | 0 | 0 | -0 |
| KXSOL15M-26DEC040830-30 | 98c | $400 | 409 | 178 | 0 | 231 | 0 | 0 |

### Paper track kc_maker (no cushion at all, so many more losing bids: not the real rule, but the best look at HOW a losing bid fills; only bids that got bought on paper): 3201 bids over 14.6 days, 38 on the losing side

**How the bid fills.** "In one go" = everything it ever got came within 5 seconds of the first contract.

| Bid size | Winners: got nothing | Winners: in one go | Winners: kept filling later | Winners got | Losers: in one go | Losers: kept filling later | Losers got |
|---|---|---|---|---|---|---|---|
| $20 | 0 | 3044 | 119 | 99 in 100 | 37 | 1 | 100 in 100 |
| $50 | 0 | 2895 | 268 | 98 in 100 | 36 | 2 | 100 in 100 |
| $100 | 0 | 2703 | 460 | 96 in 100 | 33 | 5 | 100 in 100 |
| $200 | 0 | 2424 | 739 | 93 in 100 | 28 | 10 | 100 in 100 |
| $400 | 0 | 2027 | 1136 | 89 in 100 | 19 | 19 | 100 in 100 |

**Do late contracts lose more?** Every contract by how long after the bid's first fill it was bought. "Per $100" = what $100 of such contracts made.

| Bid size | First 5 s: contracts (on losing bids), per $100 | 5-15 s: contracts (on losing bids), per $100 | 15-60 s: contracts (on losing bids), per $100 | Later: contracts (on losing bids), per $100 |
|---|---|---|---|---|
| $20 | 61,978 (753), +$0.28 | 898 (9), +$0.84 | 394 (0), +$2.12 | 20 (0), +$2.82 |
| $50 | 150,422 (1,892), +$0.23 | 4,723 (23), +$1.44 | 2,163 (17), +$1.26 | 145 (0), +$2.93 |
| $100 | 285,756 (3,629), +$0.20 | 16,203 (164), +$0.88 | 7,413 (92), +$0.76 | 831 (0), +$3.24 |
| $200 | 522,539 (6,822), +$0.13 | 51,524 (441), +$0.94 | 25,577 (525), -$0.05 | 3,325 (0), +$2.94 |
| $400 | 906,177 (11,664), +$0.10 | 150,013 (1,849), +$0.47 | 87,280 (1,893), -$0.21 | 10,056 (187), +$0.87 |

**Money made a day, by rule.** "Leave it" is what the bot does today.

| Rule | $20 bids | $50 bids | $100 bids | $200 bids | $400 bids |
|---|---|---|---|---|---|
| Leave it | +$12.99 (worst bid -$19.97) | +$30.35 (worst bid -$49.92) | +$53.46 (worst bid -$99.99) | +$83.77 (worst bid -$200.00) | +$102.51 (worst bid -$399.99) |
| Cancel the rest at the first fill (not doable: a look takes up to 12 s) | +$7.43 (worst bid -$19.97) | +$17.86 (worst bid -$49.88) | +$34.35 (worst bid -$99.76) | +$48.31 (worst bid -$200.00) | +$14.58 (worst bid -$399.99) |
| Cancel the rest 5 s after the first fill | +$11.88 (worst bid -$19.97) | +$23.66 (worst bid -$49.92) | +$38.27 (worst bid -$99.99) | +$45.56 (worst bid -$200.00) | +$61.44 (worst bid -$399.99) |
| Cancel the rest 15 s after the first fill | +$12.39 (worst bid -$19.97) | +$28.23 (worst bid -$49.92) | +$47.86 (worst bid -$99.99) | +$78.12 (worst bid -$200.00) | +$109.01 (worst bid -$399.99) |
| Cancel the rest 30 s after the first fill | +$12.76 (worst bid -$19.97) | +$29.15 (worst bid -$49.92) | +$51.44 (worst bid -$99.99) | +$75.18 (worst bid -$200.00) | +$75.61 (worst bid -$399.99) |
| Cancel the rest 60 s after the first fill | +$12.95 (worst bid -$19.97) | +$30.07 (worst bid -$49.92) | +$51.67 (worst bid -$99.99) | +$77.25 (worst bid -$200.00) | +$96.68 (worst bid -$399.99) |
| Cancel what's left 30 s before the end | +$12.97 (worst bid -$19.97) | +$30.31 (worst bid -$49.92) | +$53.37 (worst bid -$99.99) | +$83.54 (worst bid -$200.00) | +$101.79 (worst bid -$399.99) |
| Cancel what's left 60 s before the end | +$11.34 (worst bid -$19.97) | +$26.18 (worst bid -$49.92) | +$44.97 (worst bid -$99.99) | +$67.34 (worst bid -$200.00) | +$69.54 (worst bid -$399.99) |
| Never take more than half the bid | +$6.69 (worst bid -$9.99) | +$16.18 (worst bid -$24.96) | +$30.46 (worst bid -$49.99) | +$53.50 (worst bid -$100.00) | +$83.86 (worst bid -$200.00) |

**Every losing bid, one by one** (contracts bought by seconds after the bid's first fill).

| Window | Price | Bid size | Wanted | First 5 s | 5-15 s | 15-60 s | Later | Never bought |
|---|---|---|---|---|---|---|---|---|
| KXHYPE15M-26NOV221615-15 | 100c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV221615-15 | 100c | $100 | 100 | 100 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV221615-15 | 100c | $400 | 401 | 401 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV221630-30 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV221630-30 | 98c | $100 | 101 | 101 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV221630-30 | 98c | $400 | 407 | 176 | 0 | 231 | 0 | -0 |
| KXSOL15M-26NOV230915-15 | 96c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXSOL15M-26NOV230915-15 | 96c | $100 | 104 | 104 | 0 | 0 | 0 | 0 |
| KXSOL15M-26NOV230915-15 | 96c | $400 | 418 | 303 | 115 | 0 | 0 | -0 |
| KXXRP15M-26NOV231200-00 | 95c | $20 | 21 | 21 | 0 | 0 | 0 | 0 |
| KXXRP15M-26NOV231200-00 | 95c | $100 | 105 | 105 | 0 | 0 | 0 | 0 |
| KXXRP15M-26NOV231200-00 | 95c | $400 | 420 | 366 | 54 | 0 | 0 | -0 |
| KXDOGE15M-26NOV231515-15 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26NOV231515-15 | 98c | $100 | 101 | 101 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26NOV231515-15 | 98c | $400 | 407 | 170 | 237 | 0 | 0 | 0 |
| KXHYPE15M-26NOV240645-45 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV240645-45 | 98c | $100 | 102 | 102 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV240645-45 | 98c | $400 | 410 | 224 | 186 | 0 | 0 | 0 |
| KXBNB15M-26NOV241100-00 | 96c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXBNB15M-26NOV241100-00 | 96c | $100 | 104 | 56 | 48 | 0 | 0 | 0 |
| KXBNB15M-26NOV241100-00 | 96c | $400 | 417 | 56 | 193 | 168 | 0 | -0 |
| KXSOL15M-26NOV241815-15 | 96c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXSOL15M-26NOV241815-15 | 96c | $100 | 103 | 103 | 0 | 0 | 0 | 0 |
| KXSOL15M-26NOV241815-15 | 96c | $400 | 415 | 415 | 0 | 0 | 0 | 0 |
| KXETH15M-26NOV250700-00 | 99c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXETH15M-26NOV250700-00 | 99c | $100 | 101 | 101 | 0 | 0 | 0 | 0 |
| KXETH15M-26NOV250700-00 | 99c | $400 | 405 | 405 | 0 | 0 | 0 | 0 |
| KXSOL15M-26NOV270500-00 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXSOL15M-26NOV270500-00 | 98c | $100 | 101 | 101 | 0 | 0 | 0 | 0 |
| KXSOL15M-26NOV270500-00 | 98c | $400 | 406 | 351 | 55 | 0 | 0 | 0 |
| KXHYPE15M-26NOV271815-15 | 97c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV271815-15 | 97c | $100 | 102 | 102 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV271815-15 | 97c | $400 | 410 | 410 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV280800-00 | 97c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV280800-00 | 97c | $100 | 103 | 103 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV280800-00 | 97c | $400 | 413 | 413 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26NOV281845-45 | 96c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26NOV281845-45 | 96c | $100 | 103 | 80 | 0 | 23 | 0 | 0 |
| KXDOGE15M-26NOV281845-45 | 96c | $400 | 414 | 80 | 0 | 334 | 0 | 0 |
| KXDOGE15M-26NOV290730-30 | 99c | $20 | 20 | 20 | 0 | 0 | 0 | -0 |
| KXDOGE15M-26NOV290730-30 | 99c | $100 | 101 | 101 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26NOV290730-30 | 99c | $400 | 404 | 153 | 19 | 232 | 0 | -0 |
| KXSOL15M-26NOV290730-30 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXSOL15M-26NOV290730-30 | 98c | $100 | 102 | 102 | 0 | 0 | 0 | 0 |
| KXSOL15M-26NOV290730-30 | 98c | $400 | 409 | 136 | 0 | 273 | 0 | 0 |
| KXXRP15M-26NOV290730-30 | 97c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXXRP15M-26NOV290730-30 | 97c | $100 | 103 | 103 | 0 | 0 | 0 | 0 |
| KXXRP15M-26NOV290730-30 | 97c | $400 | 412 | 327 | 35 | 50 | 0 | 0 |
| KXSOL15M-26NOV291315-15 | 99c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXSOL15M-26NOV291315-15 | 99c | $100 | 101 | 101 | 0 | 0 | 0 | 0 |
| KXSOL15M-26NOV291315-15 | 99c | $400 | 404 | 367 | 37 | 0 | 0 | 0 |
| KXXRP15M-26NOV291315-15 | 99c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXXRP15M-26NOV291315-15 | 99c | $100 | 100 | 100 | 0 | 0 | 0 | 0 |
| KXXRP15M-26NOV291315-15 | 99c | $400 | 403 | 403 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV291330-30 | 99c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV291330-30 | 99c | $100 | 100 | 100 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV291330-30 | 99c | $400 | 402 | 402 | 0 | 0 | 0 | -0 |
| KXBTC15M-26NOV292100-00 | 97c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXBTC15M-26NOV292100-00 | 97c | $100 | 102 | 102 | 0 | 0 | 0 | 0 |
| KXBTC15M-26NOV292100-00 | 97c | $400 | 410 | 410 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26NOV292100-00 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26NOV292100-00 | 98c | $100 | 102 | 62 | 40 | 0 | 0 | 0 |
| KXDOGE15M-26NOV292100-00 | 98c | $400 | 409 | 62 | 347 | 0 | 0 | -0 |
| KXHYPE15M-26NOV300800-00 | 99c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV300800-00 | 99c | $100 | 100 | 100 | 0 | 0 | 0 | -0 |
| KXHYPE15M-26NOV300800-00 | 99c | $400 | 402 | 402 | 0 | 0 | 0 | -0 |
| KXBNB15M-26NOV300815-15 | 97c | $20 | 20 | 11 | 9 | 0 | 0 | 0 |
| KXBNB15M-26NOV300815-15 | 97c | $100 | 103 | 11 | 22 | 69 | 0 | 0 |
| KXBNB15M-26NOV300815-15 | 97c | $400 | 414 | 11 | 22 | 193 | 187 | -0 |
| KXHYPE15M-26NOV301130-30 | 96c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV301130-30 | 96c | $100 | 104 | 104 | 0 | 0 | 0 | 0 |
| KXHYPE15M-26NOV301130-30 | 96c | $400 | 418 | 288 | 130 | 0 | 0 | 0 |
| KXHYPE15M-26DEC010000-00 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | -0 |
| KXHYPE15M-26DEC010000-00 | 98c | $100 | 102 | 102 | 0 | 0 | 0 | -0 |
| KXHYPE15M-26DEC010000-00 | 98c | $400 | 408 | 189 | 114 | 105 | 0 | -0 |
| KXBTC15M-26DEC010430-30 | 96c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC010430-30 | 96c | $100 | 103 | 103 | 0 | 0 | 0 | -0 |
| KXBTC15M-26DEC010430-30 | 96c | $400 | 415 | 415 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC011945-45 | 100c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC011945-45 | 100c | $100 | 100 | 100 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC011945-45 | 100c | $400 | 402 | 402 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC020030-30 | 96c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC020030-30 | 96c | $100 | 103 | 103 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC020030-30 | 96c | $400 | 414 | 414 | 0 | 0 | 0 | -0 |
| KXXRP15M-26DEC020030-30 | 96c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXXRP15M-26DEC020030-30 | 96c | $100 | 103 | 103 | 0 | 0 | 0 | 0 |
| KXXRP15M-26DEC020030-30 | 96c | $400 | 415 | 415 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26DEC020730-30 | 96c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26DEC020730-30 | 96c | $100 | 104 | 51 | 53 | 0 | 0 | 0 |
| KXDOGE15M-26DEC020730-30 | 96c | $400 | 416 | 51 | 57 | 308 | 0 | 0 |
| KXBTC15M-26DEC030845-45 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030845-45 | 98c | $100 | 101 | 101 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030845-45 | 98c | $400 | 407 | 407 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030945-45 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030945-45 | 98c | $100 | 101 | 101 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC030945-45 | 98c | $400 | 406 | 406 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26DEC040830-30 | 95c | $20 | 21 | 21 | 0 | 0 | 0 | 0 |
| KXDOGE15M-26DEC040830-30 | 95c | $100 | 105 | 105 | 0 | 0 | 0 | -0 |
| KXDOGE15M-26DEC040830-30 | 95c | $400 | 421 | 421 | 0 | 0 | 0 | 0 |
| KXSOL15M-26DEC040830-30 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXSOL15M-26DEC040830-30 | 98c | $100 | 102 | 102 | 0 | 0 | 0 | 0 |
| KXSOL15M-26DEC040830-30 | 98c | $400 | 409 | 409 | 0 | 0 | 0 | 0 |
| KXXRP15M-26DEC050330-30 | 96c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXXRP15M-26DEC050330-30 | 96c | $100 | 104 | 104 | 0 | 0 | 0 | 0 |
| KXXRP15M-26DEC050330-30 | 96c | $400 | 416 | 286 | 130 | 0 | 0 | -0 |
| KXBTC15M-26DEC051945-45 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC051945-45 | 98c | $100 | 102 | 102 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC051945-45 | 98c | $400 | 408 | 408 | 0 | 0 | 0 | 0 |
| KXXRP15M-26DEC060600-00 | 96c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXXRP15M-26DEC060600-00 | 96c | $100 | 104 | 104 | 0 | 0 | 0 | 0 |
| KXXRP15M-26DEC060600-00 | 96c | $400 | 417 | 300 | 117 | 0 | 0 | -0 |
| KXBTC15M-26DEC060630-30 | 98c | $20 | 20 | 20 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC060630-30 | 98c | $100 | 102 | 102 | 0 | 0 | 0 | 0 |
| KXBTC15M-26DEC060630-30 | 98c | $400 | 409 | 409 | 0 | 0 | 0 | 0 |

