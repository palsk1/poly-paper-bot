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
| today's rule | 1,581 / 26, +$110.17 | 1,343 / 38, -$59.29 | 1,000 / 19, +$28.03 | 3,923 / 83, +$78.91 |
| today + held 30 s | 1,304 / 14, +$132.21 | 1,024 / 16, +$40.63 | 664 / 8, +$36.97 | 2,992 / 38, +$209.81 |
| new without the 30 s | 1,156 / 20, +$116.25 | 924 / 23, +$24.01 | 572 / 7, +$82.78 | 2,652 / 49, +$223.04 |
| NEW RULE | 905 / 6, +$150.56 | 681 / 8, +$63.91 | 351 / 3, +$46.58 | 1,937 / 16, +$261.05 |
| new, held 15 s | 1,007 / 10, +$144.44 | 791 / 13, +$57.06 | 449 / 5, +$52.87 | 2,247 / 27, +$254.38 |
| new, held 60 s | 710 / 4, +$111.31 | 509 / 6, +$38.38 | 223 / 2, +$27.91 | 1,443 / 12, +$177.60 |

- NEW RULE: +$3.53 a day, luck range +$2.54 to +$4.49 (74 days), worst day -$14.21
- today's rule: +$1.07 a day, luck range -$1.01 to +$3.06, worst day -$42.86
- Difference: +$2.46 a day, luck range +$0.67 to +$4.39

### Pair by pair, and on other rounds the rule was not chosen on (metals, oil, gas)

| | today's rule | today + held 30 s | NEW RULE |
|---|---|---|---|
| EUR/USD | 947 / 18, +$34.04 | 738 / 8, +$60.73 | 458 / 4, +$60.18 |
| GBP/USD | 711 / 15, +$18.74 | 522 / 6, +$43.80 | 332 / 2, +$47.90 |
| USD/JPY | 1,008 / 22, +$21.59 | 796 / 10, +$55.72 | 526 / 3, +$76.07 |
| USD/CAD | 629 / 13, +$19.73 | 475 / 5, +$45.44 | 327 / 2, +$51.47 |
| AUD/USD | 627 / 16, -$15.18 | 461 / 9, +$4.12 | 293 / 5, +$25.44 |
| Gold + silver | 2,078 / 19, +$184.78 | 1,347 / 8, +$125.38 | 619 / 6, +$38.41 |
| Oil | 2,037 / 43, +$57.59 | 1,485 / 18, +$127.76 | 851 / 7, +$146.73 |
| Natural gas | 918 / 29, +$1.95 | 705 / 16, +$38.39 | 421 / 11, +$20.39 |
| Copper, platinum, palladium | 1,966 / 49, +$17.76 | 1,333 / 30, +$2.56 | 723 / 11, +$54.15 |

### Fresh rounds (currency pairs from 19 Dec, gold and silver from 28 Nov)

| Rule | Currency pairs | Gold + silver |
|---|---|---|
| today's rule | 366 / 14, -$56.16 | - |
| today + held 30 s | 215 / 6, -$19.99 | - |
| new without the 30 s | 181 / 4, +$13.10 | - |
| NEW RULE | 102 / 0, +$20.53 | - |
| new, held 15 s | 130 / 1, +$19.35 | - |
| new, held 60 s | 71 / 0, +$15.08 | - |

- NEW RULE: +$2.57 a day, luck range +$1.73 to +$3.43 (8 days), worst day +$0.30
- today's rule: -$7.02 a day, luck range -$14.12 to +$0.59, worst day -$22.33
- Difference: +$9.59 a day, luck range +$1.96 to +$16.91
