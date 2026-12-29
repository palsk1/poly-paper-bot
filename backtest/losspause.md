# Does pausing a real bot after lost bids help? (29 Dec 2026)

Jan's ask: the fx bot lost at 08:16 and 11:31 on 28 Dec, stopped for the day, and Jan had to start it by hand. New rule he
wants: 2 lost bids inside 2 hours = 4 hours off, otherwise keep going. His hunch: the pauses cost more than they save.

**Short answer: over the long history he is right, and his rule is better than the old one. But it is cents a day.**

| $5 bids | Never pause | Old rule (rest of the day) | Jan's rule (2 in 2 h, 4 h off) |
|---|---|---|---|
| Crypto, 5 months of rounds | +$513 | +$463 | +$492 |
| Currencies and metals, 3 months | +$244 | +$209 | +$235 |
| Real crypto bot's own bids, 22 Nov-28 Dec | +$67 | +$65 | +$71 |
| Paper twin of the fx bot, 11-28 Dec | -$8 | +$1 | -$11 |

- **Why pausing doesn't help:** a lost bid says almost nothing about the next hours. In the crypto history 1 bid in 172 loses.
  In the 4 hours after two quick losses it is 1 in 160. So a pause mostly skips winners.
- **December is the exception.** While the real bots were really paused (12-28 Dec), the crypto twin made +$1.59 and the fx
  twin lost $9.24, so those pauses saved about $8. The fx paper bids have had a bad run (16 lost of 980, 1 in 61, against
  1 in 111 in the history), and in a bad run every rule that bets less looks good.
- **Other rules tried (12):** "3 lost inside 2 hours, 4 hours off" made a little more than Jan's in all four sets (+$516, +$244,
  +$72, -$8), but only because it almost never pauses. The gap is 10-15 cents a day per bot. Not worth less protection.
- **What the pause is for:** a brake if something breaks or the market goes wild (14 Dec: three coins lost in one round).
  Jan's rule keeps that brake. The -$20 total stop is a separate rule and stays.
- **What it gives up:** losses spread over the day no longer stop the bot. A bad day can go past 2 lost bids.
- Weak spots: history looks once a minute (the real bots every 15 seconds); the crypto twin looks every 5 minutes, so it
  shows fewer bids than the real bot would have made. The real crypto bot's own bids have holes where it was paused. The
  crypto history overlaps the real bot's weeks.

**Jan's pick (29 Dec): no pause at all, only the $20 total stop, on both real bots.**

Rebuild: `losspause.py` (TOOLS.md).

<!-- tables -->

### What each pause rule would have made ($5 bids)

Each cell: total P&L, lost bids, worst day, deepest fall from a top, number of pauses.

| Rule | crypto history | crypto real | fx history | fx paper |
|---|---|---|---|---|
| never pause | +$512.66, 132 lost, worst -$18.46, fall $41, 0 pauses | +$67.44, 26 lost, worst -$15.76, fall $22, 0 pauses | +$243.94, 56 lost, worst -$12.87, fall $23, 0 pauses | -$7.68, 16 lost, worst -$11.57, fall $25, 0 pauses |
| today: 2 in a day, rest of the day off | +$462.92, 113 lost, worst -$19.19, fall $38, 29 pauses | +$65.34, 25 lost, worst -$11.00, fall $21, 7 pauses | +$209.02, 51 lost, worst -$9.70, fall $21, 13 pauses | +$1.22, 11 lost, worst -$8.21, fall $17, 4 pauses |
| **Jan's: 2 in 2 h, off 4 h** | +$492.06, 128 lost, worst -$24.58, fall $43, 25 pauses | +$70.66, 25 lost, worst -$11.00, fall $19, 3 pauses | +$234.96, 56 lost, worst -$12.87, fall $23, 4 pauses | -$11.37, 16 lost, worst -$13.07, fall $27, 3 pauses |
| 2 in 2 h, off 1 h | +$502.61, 132 lost, worst -$19.39, fall $41, 26 pauses | +$67.29, 26 lost, worst -$15.79, fall $22, 3 pauses | +$242.22, 56 lost, worst -$12.87, fall $23, 4 pauses | -$8.99, 16 lost, worst -$12.16, fall $26, 3 pauses |
| 2 in 2 h, off 2 h | +$502.66, 130 lost, worst -$22.01, fall $42, 25 pauses | +$66.53, 26 lost, worst -$15.99, fall $22, 3 pauses | +$240.12, 56 lost, worst -$12.87, fall $23, 4 pauses | -$9.49, 16 lost, worst -$12.51, fall $26, 3 pauses |
| 2 in 2 h, off 8 h | +$467.57, 126 lost, worst -$18.34, fall $45, 24 pauses | +$68.73, 25 lost, worst -$11.00, fall $19, 3 pauses | +$228.14, 56 lost, worst -$15.00, fall $23, 4 pauses | -$14.41, 16 lost, worst -$14.36, fall $28, 3 pauses |
| 2 in 1 h, off 4 h | +$493.25, 129 lost, worst -$24.58, fall $43, 22 pauses | +$70.66, 25 lost, worst -$11.00, fall $19, 3 pauses | +$238.43, 56 lost, worst -$12.87, fall $23, 3 pauses | -$9.85, 16 lost, worst -$13.07, fall $27, 2 pauses |
| 2 in 4 h, off 4 h | +$491.07, 128 lost, worst -$24.58, fall $44, 26 pauses | +$70.66, 25 lost, worst -$11.00, fall $19, 3 pauses | +$228.24, 56 lost, worst -$12.87, fall $23, 7 pauses | -$6.51, 15 lost, worst -$13.07, fall $27, 3 pauses |
| 2 in 6 h, off 4 h | +$488.83, 126 lost, worst -$24.58, fall $44, 31 pauses | +$70.66, 25 lost, worst -$11.00, fall $19, 4 pauses | +$224.49, 56 lost, worst -$12.87, fall $24, 9 pauses | -$8.90, 15 lost, worst -$14.64, fall $28, 5 pauses |
| 3 in 2 h, off 4 h | +$515.91, 129 lost, worst -$18.46, fall $42, 8 pauses | +$72.20, 25 lost, worst -$11.00, fall $19, 1 pauses | +$243.94, 56 lost, worst -$12.87, fall $23, 0 pauses | -$7.68, 16 lost, worst -$11.57, fall $25, 0 pauses |
| 3 in 6 h, off 4 h | +$510.73, 129 lost, worst -$18.46, fall $42, 11 pauses | +$72.20, 25 lost, worst -$11.00, fall $19, 1 pauses | +$243.94, 56 lost, worst -$12.87, fall $23, 0 pauses | -$8.35, 16 lost, worst -$11.57, fall $25, 1 pauses |
| 3 in 24 h, off 12 h | +$472.84, 119 lost, worst -$18.03, fall $46, 22 pauses | +$68.03, 25 lost, worst -$11.00, fall $19, 2 pauses | +$234.92, 54 lost, worst -$13.23, fall $26, 5 pauses | -$14.25, 15 lost, worst -$12.48, fall $25, 4 pauses |
| 1 loss, off 1 h | +$494.85, 129 lost, worst -$17.30, fall $42, 99 pauses | +$69.31, 25 lost, worst -$15.79, fall $23, 22 pauses | +$222.02, 56 lost, worst -$13.12, fall $24, 53 pauses | -$3.43, 14 lost, worst -$10.77, fall $23, 14 pauses |
| 1 loss, off 4 h | +$456.36, 118 lost, worst -$18.76, fall $41, 90 pauses | +$60.64, 24 lost, worst -$11.00, fall $21, 21 pauses | +$205.15, 51 lost, worst -$13.94, fall $28, 48 pauses | -$0.43, 12 lost, worst -$12.30, fall $22, 12 pauses |

- crypto history: 11 Jul to 23 Dec, 22704 bought bids, 132 lost
- crypto real: 22 Nov to 28 Dec, 5522 bought bids, 26 lost
- fx history: 24 Sep to 18 Dec, 6198 bought bids, 56 lost
- fx paper: 11 Dec to 28 Dec, 980 bought bids, 16 lost

### Difference a day against today's rule (whole days re-drawn 4,000 times)

- crypto history, Jan's: +$0.18 a day, luck range -$0.08 to +$0.42
- crypto history, never pause: +$0.30 a day, luck range +$0.05 to +$0.55
- crypto real, Jan's: +$0.14 a day, luck range -$0.03 to +$0.40
- crypto real, never pause: +$0.06 a day, luck range -$0.24 to +$0.36
- fx history, Jan's: +$0.36 a day, luck range +$0.07 to +$0.67
- fx history, never pause: +$0.48 a day, luck range +$0.14 to +$0.87
- fx paper, Jan's: -$0.90 a day, luck range -$1.60 to -$0.24
- fx paper, never pause: -$0.64 a day, luck range -$1.14 to -$0.19

### Do lost bids come in clusters?

| Set | After | When | Bids | Lost | One in | P&L |
|---|---|---|---|---|---|---|
| crypto history | any time | all | 22704 | 132 | 172 | +$512.66 |
| crypto history | one lost bid | 0-2 h after | 1194 | 7 | 171 | +$33.84 |
| crypto history | one lost bid | 2-4 h after | 1267 | 7 | 181 | +$43.12 |
| crypto history | one lost bid | 0-4 h after | 2366 | 14 | 169 | +$69.39 |
| crypto history | one lost bid | 4-8 h after | 2381 | 17 | 140 | +$54.58 |
| crypto history | two lost bids inside 2 h | 0-2 h after | 333 | 2 | 166 | +$11.72 |
| crypto history | two lost bids inside 2 h | 2-4 h after | 323 | 2 | 162 | +$10.78 |
| crypto history | two lost bids inside 2 h | 0-4 h after | 642 | 4 | 160 | +$20.78 |
| crypto history | two lost bids inside 2 h | 4-8 h after | 637 | 4 | 159 | +$18.52 |
| crypto real | any time | all | 5522 | 26 | 212 | +$67.44 |
| crypto real | one lost bid | 0-2 h after | 203 | 1 | 203 | +$2.56 |
| crypto real | one lost bid | 2-4 h after | 227 | 1 | 227 | +$4.24 |
| crypto real | one lost bid | 0-4 h after | 430 | 2 | 215 | +$6.80 |
| crypto real | one lost bid | 4-8 h after | 524 | 4 | 131 | -$0.83 |
| crypto real | two lost bids inside 2 h | 0-2 h after | 28 | 0 | - | +$0.91 |
| crypto real | two lost bids inside 2 h | 2-4 h after | 27 | 1 | 27 | -$4.13 |
| crypto real | two lost bids inside 2 h | 0-4 h after | 55 | 1 | 55 | -$3.22 |
| crypto real | two lost bids inside 2 h | 4-8 h after | 56 | 0 | - | +$1.94 |
| fx history | any time | all | 6198 | 56 | 111 | +$243.94 |
| fx history | one lost bid | 0-2 h after | 512 | 1 | 512 | +$36.18 |
| fx history | one lost bid | 2-4 h after | 424 | 4 | 106 | +$12.53 |
| fx history | one lost bid | 0-4 h after | 915 | 5 | 183 | +$46.98 |
| fx history | one lost bid | 4-8 h after | 885 | 6 | 148 | +$43.25 |
| fx history | two lost bids inside 2 h | 0-2 h after | 51 | 0 | - | +$3.82 |
| fx history | two lost bids inside 2 h | 2-4 h after | 65 | 0 | - | +$5.15 |
| fx history | two lost bids inside 2 h | 0-4 h after | 116 | 0 | - | +$8.98 |
| fx history | two lost bids inside 2 h | 4-8 h after | 92 | 0 | - | +$6.83 |
| fx paper | any time | all | 980 | 16 | 61 | -$7.68 |
| fx paper | one lost bid | 0-2 h after | 103 | 3 | 34 | -$6.93 |
| fx paper | one lost bid | 2-4 h after | 100 | 2 | 50 | -$3.33 |
| fx paper | one lost bid | 0-4 h after | 191 | 4 | 48 | -$5.90 |
| fx paper | one lost bid | 4-8 h after | 165 | 3 | 55 | -$1.84 |
| fx paper | two lost bids inside 2 h | 0-2 h after | 21 | 0 | - | +$1.81 |
| fx paper | two lost bids inside 2 h | 2-4 h after | 29 | 0 | - | +$1.88 |
| fx paper | two lost bids inside 2 h | 0-4 h after | 50 | 0 | - | +$3.69 |
| fx paper | two lost bids inside 2 h | 4-8 h after | 43 | 0 | - | +$3.04 |

### What the paper twin did while the real bot was paused: crypto bot, twin kc_maker_safe_usd (looks every 5 min, so fewer bids)

| Paused (UTC) | Hours | Twin's bids | Lost | P&L at $5 |
|---|---|---|---|---|
| 12 Dec 08:31 to 12 Dec 09:44 | 1.2 | 4 | 0 | +$0.18 |
| 14 Dec 14:46 to 14 Dec 15:26 | 0.7 | 1 | 0 | +$0.04 |
| 20 Dec 11:31 to 20 Dec 14:41 | 3.2 | 6 | 0 | +$0.11 |
| 21 Dec 17:01 to 22 Dec 00:00 | 7.0 | 19 | 0 | +$0.58 |
| 22 Dec 22:31 to 23 Dec 00:00 | 1.5 | 5 | 0 | +$0.12 |
| 27 Dec 21:01 to 28 Dec 00:00 | 3.0 | 19 | 0 | +$0.56 |
| **All** | 16.5 | 54 | 0 | **+$1.59** |

### What the paper twin did while the real bot was paused: fx bot, twin kc_maker_fxmetal_core

| Paused (UTC) | Hours | Twin's bids | Lost | P&L at $5 |
|---|---|---|---|---|
| 14 Dec 14:01 to 14 Dec 15:26 | 1.4 | 10 | 1 | -$4.12 |
| 15 Dec 13:01 to 15 Dec 23:06 | 10.1 | 40 | 1 | -$2.07 |
| 18 Dec 19:31 to 19 Dec 00:00 | 4.5 | 8 | 0 | +$0.65 |
| 24 Dec 12:31 to 24 Dec 13:40 | 1.2 | 5 | 0 | +$0.26 |
| 28 Dec 10:31 to 28 Dec 16:42 | 6.2 | 19 | 1 | -$3.94 |
| **All** | 23.3 | 82 | 3 | **-$9.24** |
