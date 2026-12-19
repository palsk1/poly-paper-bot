# Open-source forex robot (TokyoFix USD/JPY), re-tested (18-19 Dec 2026)

Jan sent github.com/ea-forexlab/open-source-forex-ea and said "backtest them". The repo holds only ONE robot
(MetaTrader 5, MIT licence, 2 commits). It was read, not run. It also advertises a broker "rebate" service, which
earns money when people trade more.

**The robot's rule.** On the 5th, 10th, 15th, 20th, 25th, 30th and last day of each month (Mon-Fri, the Japanese
"gotobi" bill-paying days), sell US dollars against yen between 00:55 and 01:10 UTC (just before Tokyo's 9:55
fixing), buy back at 02:00 UTC, or earlier if the price goes 15 pips against it. Its only proof: one 2022-2026 run,
264 trades, +$401 (account size not shown), no commission, no years held back.

**How we tested it.** `fxea.py` rebuilds the rule minute by minute on Dukascopy's free bid AND ask prices (the real
gap at that minute), 2010-2022 so far (about 7 days in 10 came in; the free source drops some days at random).
2010-2021 are years the robot never saw. Costs: Dukascopy's own gap, and the same plus 1 pip a trade (what a small
retail account really pays).

**Answer in plain words.**
- In the years it never saw, it made about **0.8 pip a trade** after real costs. Exam: "Ahead, but could be luck".
- But **selling at that same hour on every other weekday made the same 0.8 pip**. So the special days add
  nothing. What's left is that USD/JPY tends to slip a little in the first Tokyo hour, on any day. That is a known,
  small drift that comes and goes by year (2010, 2012, 2014, 2019: about zero or below).
- The classic gotobi trade (buy at 00:00, sell at the 9:55 fix) lost money after costs in 2010-2021.
- **On a $300 pot** the smallest forex trade (0.01 lot) is already the robot's size: about 7 cents a pip. 13 years
  of this robot = about **$32 in total, $2.50 a year**. More would need 10-50x borrowing on a $300 account.
- **Kalshi fx rounds:** on Kalshi's real USD/JPY 15-minute rounds since 23 Sep, the 01:00 UTC round's "ends lower"
  side already costs 56c on an average day and 66c on a robot day. 16 years of prices say that round ends lower
  only 55 times in 100 (59 on robot days), so at those prices there is nothing left to buy. The 13-for-13 on
  robot days since September is a hot streak in 13 bets, not a rule. It also doesn't touch the real fx bot,
  which bets only in the last 5 minutes on sides already far from the start price.

**Ceiling (rough guess):** at most about $2-3 a year on $300; money needed: $300; it stops growing only through
borrowing; bad day: -$1 (one 15-pip stop at 0.01 lot).

**Verdict: dropped, no track.** Don't redo the gotobi / Tokyo-fix idea the same way.

<!-- tables -->

Data: Dukascopy USD/JPY 1-minute bid + ask, 2010-01-01 to 2022-12-30, 1,897 weekdays (414 robot days).

### The robot exactly, Dukascopy's own bid/ask gap, no commission (like the robot's own test)

| Years | Trades | Pips a trade | Pips in total | Winners | Luck score (2+ = hard to get by luck) |
|---|---|---|---|---|---|
| 2010-2021 (never seen by the robot) | 370 | +1.77 | +656 | 56 in 100 | +3.1 |
| 2022-2026 (the years it was shown on) | 44 | +5.58 | +246 | 64 in 100 | +2.3 |
| all | 414 | +2.18 | +902 | 57 in 100 | +3.8 |

### The robot exactly, plus 1 pip more a trade (what a small retail account really pays: wider gap or commission)

| Years | Trades | Pips a trade | Pips in total | Winners | Luck score (2+ = hard to get by luck) |
|---|---|---|---|---|---|
| 2010-2021 (never seen by the robot) | 370 | +0.77 | +286 | 52 in 100 | +1.4 |
| 2022-2026 (the years it was shown on) | 44 | +4.58 | +202 | 64 in 100 | +1.9 |
| all | 414 | +1.18 | +488 | 54 in 100 | +2.1 |

### Year by year (own gap, no commission)

| Year | Robot days: trades / pips | Every other weekday, same trade: trades / pips a trade |
|---|---|---|
| 2010 | 38 / +38 (+1.01 a trade) | 148 / -0.03 |
| 2011 | 38 / +105 (+2.77 a trade) | 145 / +1.22 |
| 2012 | 40 / -3 (-0.07 a trade) | 151 / +0.21 |
| 2013 | 52 / +19 (+0.36 a trade) | 168 / +2.06 |
| 2014 | 41 / +61 (+1.50 a trade) | 148 / -0.75 |
| 2018 | 38 / +105 (+2.75 a trade) | 138 / +1.12 |
| 2019 | 46 / +80 (+1.74 a trade) | 153 / -0.18 |
| 2020 | 37 / +169 (+4.55 a trade) | 137 / +3.13 |
| 2021 | 40 / +82 (+2.04 a trade) | 141 / +0.40 |
| 2022 | 44 / +246 (+5.58 a trade) | 150 / +3.58 |

### Is it the day, or just the hour? Same sale on every non-robot weekday

| Years | Trades | Pips a trade | Pips in total | Winners | Luck score (2+ = hard to get by luck) |
|---|---|---|---|---|---|
| 2010-2021 other weekdays | 1329 | +0.79 | +1052 | 53 in 100 | +2.4 |
| 2022-2026 other weekdays | 150 | +3.58 | +537 | 53 in 100 | +2.5 |

### The gotobi move itself (middle price, pips; no costs)

| Years | Days | 00:00 -> 00:55 UTC (before the fix) | 00:55 -> 02:00 (the robot's hour) | Other weekdays 00:00->00:55 | Other weekdays 00:55->02:00 |
|---|---|---|---|---|---|
| 2010-2015 | 209 | +0.73 | -0.05 | +1.91 | -1.41 |
| 2016-2021 | 161 | +1.42 | -2.94 | +0.91 | -1.43 |
| 2022-2026 | 44 | +3.14 | -5.51 | +4.61 | -3.43 |

### Nearby settings (found by looking, all years, own gap + 1 pip)

| Stop | Exit | Trades | Pips a trade 2010-2021 | Pips a trade 2022-2026 |
|---|---|---|---|---|
| 10 pips | 01:30 | 414 | +0.14 | +2.31 |
| 10 pips | 02:00 | 414 | +0.57 | +4.80 |
| 10 pips | 03:00 | 414 | +1.15 | +3.83 |
| 15 pips | 01:30 | 414 | +0.23 | +2.44 |
| 15 pips | 02:00 | 414 | +0.77 | +4.58 |
| 15 pips | 03:00 | 414 | +1.16 | +3.18 |
| 25 pips | 01:30 | 414 | +0.08 | +2.58 |
| 25 pips | 02:00 | 414 | +0.45 | +4.32 |
| 25 pips | 03:00 | 414 | +1.03 | +3.34 |
| none pips | 01:30 | 414 | -0.41 | +2.66 |
| none pips | 02:00 | 414 | -0.26 | +3.81 |
| none pips | 03:00 | 414 | +0.33 | +3.15 |

Buy at 00:00, sell at the 00:55 fix (the textbook gotobi trade), own gap + 1 pip: 2010-2021 -0.54 pips a trade, 2022-2026 +1.43 (414 trades).

### On a $300 pot

The robot risks 0.5 in 100 of the account per trade: $1.50 on a $300 pot. The smallest forex trade (0.01 lot) already risks about $1.00 at the 15-pip stop, so a $300 pot trades 0.01 lot. At 0.01 lot one pip is about $0.067. Over 13.0 years with 1 pip of real cost: +488 pips = about $+32.50 in total, $+2.50 a year.

### Exam (per $100 risked at the stop, 1 pip of real cost, only the years the robot never saw)

Verdict: **Ahead, but could be luck**; per $100 risked: 6.07; trades 370.
Its own years 2022-2026 for comparison: **Promising, needs more bets**; per $100 risked: 31.89.

### Does it help the Kalshi fx rounds?

Made-up 15-minute USD/JPY rounds (Kalshi style: start price at :00/:15/:30/:45, settles on the price at the end).

| Round (UTC) | Robot days: ended lower, per 100 (rounds) | Other weekdays: ended lower, per 100 | Robot days 2022-2026 |
|---|---|---|---|
| 00:45-01:00 | 56 (414) | 50 (1474) | 55 (44) |
| 01:00-01:15 | 59 (408) | 55 (1469) | 60 (43) |
| 01:15-01:30 | 52 (412) | 49 (1471) | 55 (44) |
| 01:30-01:45 | 53 (412) | 54 (1465) | 52 (44) |
| 01:45-02:00 | 56 (410) | 48 (1464) | 45 (44) |

Kalshi's real USD/JPY rounds, 2026-09-23 to 2026-12-18: buy No ("ends lower") in the round's first minute at the real price + fee (books with a gap over 10c skipped).

| Round (UTC) | Days | Rounds | No won, per 100 | Average No price | P&L per $100 | Robot days: rounds / No won / P&L per $100 |
|---|---|---|---|---|---|---|
| 00:45 | all weekdays | 60 | 47 | 56c | -19.3 | 13 / 10 / +23.0 |
| 01:00 | all weekdays | 61 | 67 | 56c | +15.5 | 13 / 13 / +47.9 |
| 01:15 | all weekdays | 58 | 48 | 54c | -14.2 | 13 / 4 / -51.9 |
| 01:30 | all weekdays | 61 | 49 | 52c | -9.0 | 13 / 6 / -12.8 |
| 01:45 | all weekdays | 60 | 58 | 57c | -0.6 | 13 / 6 / -25.3 |

