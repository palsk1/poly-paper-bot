# Open-source forex robot (TokyoFix USD/JPY), re-tested (18-19 Dec 2026)

Jan sent github.com/ea-forexlab/open-source-forex-ea and said "backtest them". The repo holds only ONE robot
(MetaTrader 5, MIT licence, 2 commits). It was read, not run. It also advertises a broker "rebate" service, which
earns money when people trade more.

**The robot's rule.** On the 5th, 10th, 15th, 20th, 25th, 30th and last day of each month (Mon-Fri, the Japanese
"gotobi" bill-paying days), sell US dollars against yen between 00:55 and 01:10 UTC (just before Tokyo's 9:55
fixing), buy back at 02:00 UTC, or earlier if the price goes 15 pips against it. Its only proof: one 2022-2026 run,
264 trades, +$401 (account size not shown), no commission, no years held back.

**How we tested it.** `fxea.py` rebuilds the rule minute by minute on Dukascopy's free bid AND ask prices (the real
gap at that minute), 2010 to 18 Dec 2026. About 7 days in 10 came in (the free source drops days at random), so
we see about 40 of the ~58 robot days a year. 2010-2021 are years the robot never saw. Costs: Dukascopy's own gap,
and the same plus 1 pip a trade (what a small retail account really pays).

**Correction (19 Dec, morning).** The first write-up (only 10 of 17 years in) said "the special days add nothing".
That was my mistake: it compared the robot WITH 1 pip of extra cost against other days WITHOUT it. At the same
cost the robot days are clearly better. The answer below is the corrected one, on all 17 years.

**Answer in plain words.**
- In the years it never saw (2010-2021) it made **+1.9 pips a trade** at Dukascopy's gap, **+0.9 with 1 pip of
  extra cost**. Exam: "Ahead, but could be luck" (the bar is high because of the ~300 ideas tried so far).
- **The special days do matter:** the same sale on other weekdays made only +0.3 pip a trade, and the robot days
  beat other weekdays in 15 of 17 years. Since 2016 the robot days have been ahead every single year. This is a
  known effect (Japanese firms buy dollars before the 9:55 fix, the price slips back after), not luck alone.
- 2010-2015 were weak (about zero), and it has been strongest in 2022-2026 (+3.8 pips with extra cost). It works
  better in some eras than others.
- The classic gotobi trade (buy at 00:00, sell at the 9:55 fix) does not pay after costs.
- **On a $300 pot:** the smallest forex trade (0.01 lot) is about 7 cents a pip. About 58 robot days a year:
  **roughly $4 a year at the unseen-years rate, $15 a year at the 2022-2026 rate**. At 5 times that size (0.05 lot,
  $5 lost at a stop, fine on $300 with normal EU forex borrowing): about $18-75 a year, worst losing stretch in 17
  years about -$62.
- **Kalshi fx rounds:** Kalshi's USD/JPY 15-minute rounds already price the dip. On robot days the "ends lower"
  side of the 01:00 UTC round costs about 66c, but history says it ends lower only 57-58 times in 100. The 00:45 round
  (62 in 100 since 2022) costs about 61c: about even after the fee. The 13-for-13 on robot days since September is
  a hot streak in 13 bets. It doesn't touch the real fx bot either (last 5 minutes, sides already far from the start).

**Ceiling (rough guess):** about $15-75 a year on $300 (0.01-0.05 lot); money needed: $300 at a forex broker (a
new account and platform, not Kalshi); grows with size until the broker's borrowing limit; bad day: -$1 to -$5
(one stop).

**Verdict: a real but tiny effect. No track** (research only, as asked). It is the first outside robot that held up
on years it never saw, but it would make less in a year than the Kalshi fx bot makes on a good day. Worth a paper
card only if Jan wants a forex-broker stream; that is his call.

<!-- tables -->

Data: Dukascopy USD/JPY 1-minute bid + ask, 2010-01-01 to 2026-12-18, 3,163 weekdays (693 robot days).

### The robot exactly, Dukascopy's own bid/ask gap, no commission (like the robot's own test)

| Years | Trades | Pips a trade | Pips in total | Winners | Luck score (2+ = hard to get by luck) |
|---|---|---|---|---|---|
| 2010-2021 (never seen by the robot) | 497 | +1.94 | +964 | 56 in 100 | +3.8 |
| 2022-2026 (the years it was shown on) | 192 | +4.81 | +924 | 57 in 100 | +3.9 |
| all | 689 | +2.74 | +1888 | 56 in 100 | +5.4 |

### The robot exactly, plus 1 pip more a trade (what a small retail account really pays: wider gap or commission)

| Years | Trades | Pips a trade | Pips in total | Winners | Luck score (2+ = hard to get by luck) |
|---|---|---|---|---|---|
| 2010-2021 (never seen by the robot) | 497 | +0.94 | +467 | 52 in 100 | +1.8 |
| 2022-2026 (the years it was shown on) | 192 | +3.81 | +732 | 56 in 100 | +3.1 |
| all | 689 | +1.74 | +1199 | 53 in 100 | +3.4 |

### Year by year (own gap, no commission)

| Year | Robot days: trades / pips | Every other weekday, same trade: trades / pips a trade |
|---|---|---|
| 2010 | 38 / +38 (+1.01 a trade) | 148 / -0.03 |
| 2011 | 38 / +105 (+2.77 a trade) | 145 / +1.22 |
| 2012 | 40 / -3 (-0.07 a trade) | 151 / +0.21 |
| 2013 | 52 / +19 (+0.36 a trade) | 168 / +2.06 |
| 2014 | 41 / +61 (+1.50 a trade) | 148 / -0.75 |
| 2015 | 44 / -44 (-1.01 a trade) | 149 / -1.26 |
| 2016 | 43 / +212 (+4.93 a trade) | 157 / -1.98 |
| 2017 | 40 / +140 (+3.51 a trade) | 123 / +0.17 |
| 2018 | 38 / +105 (+2.75 a trade) | 138 / +1.12 |
| 2019 | 46 / +80 (+1.74 a trade) | 153 / -0.18 |
| 2020 | 37 / +169 (+4.55 a trade) | 137 / +3.13 |
| 2021 | 40 / +82 (+2.04 a trade) | 141 / +0.40 |
| 2022 | 44 / +246 (+5.58 a trade) | 150 / +3.58 |
| 2023 | 38 / +113 (+2.96 a trade) | 140 / +1.03 |
| 2024 | 38 / +127 (+3.35 a trade) | 137 / -0.32 |
| 2025 | 38 / +264 (+6.95 a trade) | 138 / -2.16 |
| 2026 | 34 / +175 (+5.14 a trade) | 139 / +0.01 |

### Is it the day, or just the hour? Same sale on every non-robot weekday

Both rows of each pair at the same cost (Dukascopy's own gap, no commission).

| Years | Trades | Pips a trade | Pips in total | Winners | Luck score (2+ = hard to get by luck) |
|---|---|---|---|---|---|
| 2010-2021 robot days | 497 | +1.94 | +964 | 56 in 100 | +3.8 |
| 2010-2021 other weekdays | 1758 | +0.33 | +574 | 51 in 100 | +1.1 |
| 2022-2026 robot days | 192 | +4.81 | +924 | 57 in 100 | +3.9 |
| 2022-2026 other weekdays | 704 | +0.48 | +339 | 45 in 100 | +0.8 |

Robot days beat the other weekdays in 15 of 17 years.

### The gotobi move itself (middle price, pips; no costs)

| Years | Days | 00:00 -> 00:55 UTC (before the fix) | 00:55 -> 02:00 (the robot's hour) | Other weekdays 00:00->00:55 | Other weekdays 00:55->02:00 |
|---|---|---|---|---|---|
| 2010-2015 | 254 | +0.99 | +0.55 | +1.59 | -0.99 |
| 2016-2021 | 244 | +2.49 | -3.45 | +0.43 | -0.98 |
| 2022-2026 | 195 | +0.41 | -5.76 | +0.77 | -0.72 |

### Nearby settings (found by looking, all years, own gap + 1 pip)

| Stop | Exit | Trades | Pips a trade 2010-2021 | Pips a trade 2022-2026 |
|---|---|---|---|---|
| 10 pips | 01:30 | 689 | +0.42 | +3.17 |
| 10 pips | 02:00 | 689 | +0.75 | +4.33 |
| 10 pips | 03:00 | 689 | +1.22 | +4.47 |
| 15 pips | 01:30 | 689 | +0.57 | +3.16 |
| 15 pips | 02:00 | 689 | +0.94 | +3.81 |
| 15 pips | 03:00 | 689 | +1.43 | +3.58 |
| 25 pips | 01:30 | 689 | +0.46 | +3.53 |
| 25 pips | 02:00 | 689 | +0.63 | +4.03 |
| 25 pips | 03:00 | 689 | +1.33 | +3.77 |
| none pips | 01:30 | 689 | +0.11 | +3.56 |
| none pips | 02:00 | 689 | -0.10 | +4.15 |
| none pips | 03:00 | 689 | +0.65 | +3.53 |

Buy at 00:00, sell at the 00:55 fix (the textbook gotobi trade), own gap + 1 pip: 2010-2021 +0.20 pips a trade, 2022-2026 -1.09 (690 trades).

### On a $300 pot

The robot risks 0.5 in 100 of the account per trade: $1.50 on a $300 pot. The smallest forex trade (0.01 lot) already risks about $1.00 at the 15-pip stop, so a $300 pot trades 0.01 lot. At 0.01 lot one pip is about $0.067. Over 17.0 years with 1 pip of real cost: +1199 pips = about $+79.93 in total, $+4.71 a year.

### Exam (per $100 risked at the stop, 1 pip of real cost, only the years the robot never saw)

Verdict: **Ahead, but could be luck**; per $100 risked: 7.2; trades 497.
Its own years 2022-2026 for comparison: **Promising, needs more bets**; per $100 risked: 27.06.

### Does it help the Kalshi fx rounds?

Made-up 15-minute USD/JPY rounds (Kalshi style: start price at :00/:15/:30/:45, settles on the price at the end).

| Round (UTC) | Robot days: ended lower, per 100 (rounds) | Other weekdays: ended lower, per 100 | Robot days 2022-2026 |
|---|---|---|---|
| 00:45-01:00 | 56 (693) | 50 (2457) | 62 (195) |
| 01:00-01:15 | 57 (686) | 53 (2452) | 58 (193) |
| 01:15-01:30 | 51 (688) | 48 (2453) | 47 (194) |
| 01:30-01:45 | 51 (690) | 53 (2447) | 50 (194) |
| 01:45-02:00 | 52 (688) | 48 (2445) | 46 (195) |

Kalshi's real USD/JPY rounds, 2026-09-23 to 2026-12-18: buy No ("ends lower") in the round's first minute at the real price + fee (books with a gap over 10c skipped).

| Round (UTC) | Days | Rounds | No won, per 100 | Average No price | P&L per $100 | Robot days: rounds / No won / P&L per $100 |
|---|---|---|---|---|---|---|
| 00:45 | all weekdays | 60 | 47 | 56c | -19.3 | 13 / 10 / +23.0 |
| 01:00 | all weekdays | 61 | 67 | 56c | +15.5 | 13 / 13 / +47.9 |
| 01:15 | all weekdays | 58 | 48 | 54c | -14.2 | 13 / 4 / -51.9 |
| 01:30 | all weekdays | 61 | 49 | 52c | -9.0 | 13 / 6 / -12.8 |
| 01:45 | all weekdays | 60 | 58 | 57c | -0.6 | 13 / 6 / -25.3 |

