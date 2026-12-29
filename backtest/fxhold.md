# An fx bid that earns more and loses less? (29 Dec 2026)

Jan: "Hitta någon strategi där vi helt enkelt tjänar mer och förlorar mindre. Så simpelt. Men, inga slarv nu."
Tool `fxhold.py`, paper only.

## Written down before the fresh rounds were read (29 Dec, 03:05 UTC)

Everything was chosen on rounds up to 18 Dec, after about 1,150 versions on the currency pairs. The rounds from
19 Dec were still downloading and nobody had looked at them.

**The rule, currency pairs only:** from 6 to 1.5 minutes left, best bid 85c or more, a usual move is the larger of the
last hour's and the last 4 hours', cushion 2.3 (2.6 when the best bid is 98c or more), and the cushion must also have
passed 15 and 30 seconds earlier. Gold and silver keep today's rule.

**Passes if**, on the currency pairs from 19 Dec, with the replay in `fxhold.py` as committed here, it makes more
dollars than today's rule AND loses fewer bids. One try. Ten days are few, so a pass is a good sign and not proof.

<!-- tables -->

Each cell: bought bids / lost, P&L at $10 a bid.

### Currency pairs, old rounds (where the rule was chosen)

| Rule | to 31 Oct | Nov | 1-18 Dec | All |
|---|---|---|---|---|
| today's rule | 1,581 / 26, +$110.17 | 1,343 / 38, -$59.29 | 993 / 19, +$26.43 | 3,916 / 83, +$77.31 |
| today + held 30 s | 1,304 / 14, +$132.21 | 1,024 / 16, +$40.63 | 659 / 8, +$35.99 | 2,987 / 38, +$208.82 |
| new without the 30 s | 1,156 / 20, +$116.25 | 924 / 23, +$24.01 | 568 / 7, +$81.80 | 2,648 / 49, +$222.06 |
| NEW RULE | 905 / 6, +$150.56 | 681 / 8, +$63.91 | 347 / 3, +$45.95 | 1,934 / 16, +$260.43 |
| new, held 15 s | 1,007 / 10, +$144.44 | 791 / 13, +$57.06 | 446 / 5, +$52.23 | 2,244 / 27, +$253.74 |
| new, held 60 s | 710 / 4, +$111.31 | 509 / 6, +$38.38 | 221 / 2, +$27.71 | 1,441 / 12, +$177.40 |

- NEW RULE: +$3.52 a day, luck range +$2.53 to +$4.48 (74 days), worst day -$14.21
- today's rule: +$1.04 a day, luck range -$1.04 to +$3.04, worst day -$42.86
- Difference: +$2.47 a day, luck range +$0.69 to +$4.42

### Pair by pair, and on other rounds the rule was not chosen on (metals, oil, gas)

| | today's rule | today + held 30 s | NEW RULE |
|---|---|---|---|
| EUR/USD | 945 / 18, +$33.74 | 737 / 8, +$60.63 | 457 / 4, +$60.08 |
| GBP/USD | 711 / 15, +$18.74 | 522 / 6, +$43.80 | 332 / 2, +$47.84 |
| USD/JPY | 1,006 / 22, +$20.99 | 794 / 10, +$55.47 | 524 / 3, +$75.81 |
| USD/CAD | 628 / 13, +$19.43 | 474 / 5, +$45.11 | 327 / 2, +$51.47 |
| AUD/USD | 625 / 16, -$15.58 | 460 / 9, +$3.82 | 293 / 5, +$25.24 |
| Gold + silver | 2,078 / 19, +$184.78 | 1,347 / 8, +$125.38 | 619 / 6, +$38.41 |
| Oil | 2,037 / 43, +$57.59 | 1,485 / 18, +$127.76 | 851 / 7, +$146.73 |
| Natural gas | 918 / 29, +$1.95 | 705 / 16, +$38.39 | 421 / 11, +$20.39 |
| Copper, platinum, palladium | 1,966 / 49, +$17.76 | 1,333 / 30, +$2.56 | 723 / 11, +$54.15 |

### Fresh rounds (currency pairs from 19 Dec, gold and silver from 28 Nov)

Not downloaded yet.
