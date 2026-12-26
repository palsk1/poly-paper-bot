# Do faster players pick off the real Kalshi bid? (13 Dec 2026)

Jan's worry: the real Kalshi crypto bot lost almost nothing for about 10 days, then had a loss most days from 6 Dec. Is that bad luck, or are pro market makers (Kalshi pays two of them on these markets, `backtest/rewards.md`) selling to us just before late swings? And does bid size matter (9 shares lost, 5 shares had a good day)?

**Short answer: it is not the pros, and it is not the bid size. It looks like a rough patch in the coins, and there is too little data to say more before about mid-January.**

- **Pros can't add losses here.** The bot's bid stays up until the window closes. When a window flips, the price falls through our bid and somebody sells to us, whoever it is. Since 23 Nov the bot placed 4,572 bids; 1,340 were never filled and **none of those 1,340 lost**; all 9 losing windows filled. So the number of losses is simply the number of windows that flipped. A faster player can change *when* our losing bid fills, not *whether* it fills.
- **Pros are not taking our good fills either.** Winning bids got about 71 of 100 shares asked for before 6 Dec and 67-73 of 100 since. No drop.
- **What changed is how often the windows flip:** about 1 per 1,000 bids (23 Nov-5 Dec) against 3-4 per 1,000 since 6 Dec. With 9 losses in all, a jump like that comes by luck about 1 time in 4 or 5. Not proven either way.
- **Bid size:** the coin price doesn't care how many contracts we hold, so size can't make a window flip. "9 shares" only happened on 98-99c bids during 6-9 Dec (28 bids, 3 lost), so it is a marker for that patch. The 5-share period (since 11 Dec 15:45 Stockholm) has already had a 2-loss day (12 Dec). Winners fill about the same at every size (76-88 of 100 at 98-99.5c).
- **Still ahead overall:** the winning bids since 23 Nov paid for about 23 losses; there were 9. Even 6-11 Dec paid for 6 and had 4.
- **The old checks agree:** `kwarn.py` (2 Dec) found our losing bids are hit within a few seconds and the price turns about 39 s later; `kpart.py` (6 Dec) found losers fill whole within 15 s. Both mean a bid can't be pulled in time, so who sold to us doesn't matter.
- **When we will know:** about 220 bids and about 0.4 losses a day. To tell "1 per 1,000" from "3 per 1,000" we need about 10-15 more losses, about 4 weeks: re-run around 10 Jan. The 98-99c paper card `kc_maker_real_no98` (compare 26 Dec) is the other open check.

Not done on purpose: rebuilding each losing window's trade list to see who sold. The point above makes it moot (every flipped window fills), and Kalshi's public trades carry no names.

Run: `python3 kpickoff.py kalshi-202611.jsonl.gz kalshi-202612.jsonl.gz` (files from the private release `live-data`).

<!-- tables -->

Bids since 23 Nov: 4572, lost 9; bids never filled: 1340, of which lost 0.
Losses the bid price expected (sum of 1 - price): 30.3; losses the wins paid for: 23.4.
1) 23 Nov-5 Dec (4-7 shares): 3 lost, 5.6 expected at the overall rate, chance of 3+ by luck 0.92
2) 6-11 Dec (8-9 shares): 4 lost, 2.5 expected at the overall rate, chance of 4+ by luck 0.25
3) since 11 Dec 15:45 Stockholm (5 shares): 2 lost, 0.9 expected at the overall rate, chance of 2+ by luck 0.22

### By period

| group | bids | lost | lost per 1,000 | losses its wins paid for | winners filled (of 100) | P&L | days |
|---|---|---|---|---|---|---|---|
| 1) 23 Nov-5 Dec (4-7 shares) | 2850 | 3 | 1.1 | 14.5 | 71 | $+55.63 | 13 |
| 2) 6-11 Dec (8-9 shares) | 1279 | 4 | 3.1 | 6.1 | 67 | $+14.53 | 6 |
| 3) since 11 Dec 15:45 Stockholm (5 shares) | 443 | 2 | 4.5 | 3.0 | 73 | $+5.06 | 3 |

### Period and cushion

| group | bids | lost | lost per 1,000 | losses its wins paid for | winners filled (of 100) | P&L | days |
|---|---|---|---|---|---|---|---|
| ('1)', 'cushion 2.6+') | 1592 | 0 | 0.0 | 7.4 | 71 | $+35.85 | 13 |
| ('1)', 'cushion under 2.6') | 1258 | 3 | 2.4 | 7.0 | 71 | $+19.79 | 13 |
| ('2)', 'cushion 2.6+') | 616 | 1 | 1.6 | 2.6 | 68 | $+11.85 | 6 |
| ('2)', 'cushion under 2.6') | 663 | 3 | 4.5 | 3.5 | 67 | $+2.68 | 6 |
| ('3)', 'cushion 2.6+') | 217 | 0 | 0.0 | 1.2 | 74 | $+5.95 | 3 |
| ('3)', 'cushion under 2.6') | 226 | 2 | 8.8 | 1.8 | 72 | $-0.90 | 3 |

### Period and price

| group | bids | lost | lost per 1,000 | losses its wins paid for | winners filled (of 100) | P&L | days |
|---|---|---|---|---|---|---|---|
| ('1)', '98-99c') | 326 | 0 | 0.0 | 3.8 | 82 | $+18.16 | 13 |
| ('1)', '99-99.5c') | 880 | 1 | 1.1 | 5.6 | 84 | $+21.04 | 13 |
| ('1)', '99.5c+') | 1571 | 1 | 0.6 | 3.4 | 61 | $+12.29 | 13 |
| ('1)', 'under 98c') | 73 | 1 | 13.7 | 1.8 | 84 | $+4.14 | 13 |
| ('2)', '98-99c') | 163 | 4 | 24.5 | 1.7 | 78 | $-20.38 | 6 |
| ('2)', '99-99.5c') | 377 | 0 | 0.0 | 2.4 | 82 | $+19.34 | 6 |
| ('2)', '99.5c+') | 712 | 0 | 0.0 | 1.4 | 57 | $+11.35 | 6 |
| ('2)', 'under 98c') | 27 | 0 | 0.0 | 0.5 | 66 | $+4.22 | 6 |
| ('3)', '98-99c') | 80 | 0 | 0.0 | 1.0 | 82 | $+4.67 | 3 |
| ('3)', '99-99.5c') | 141 | 0 | 0.0 | 0.9 | 83 | $+4.40 | 3 |
| ('3)', '99.5c+') | 190 | 1 | 5.3 | 0.4 | 60 | $-2.93 | 3 |
| ('3)', 'under 98c') | 32 | 1 | 31.2 | 0.8 | 87 | $-1.08 | 3 |

### Price and bid size (shares)

| group | bids | lost | lost per 1,000 | losses its wins paid for | winners filled (of 100) | P&L | days |
|---|---|---|---|---|---|---|---|
| ('98-99c', 4) | 202 | 0 | 0.0 | 2.4 | 83 | $+9.33 | 8 |
| ('98-99c', 5) | 100 | 0 | 0.0 | 1.2 | 82 | $+5.87 | 5 |
| ('98-99c', 6) | 59 | 0 | 0.0 | 0.6 | 81 | $+3.83 | 3 |
| ('98-99c', 7) | 38 | 0 | 0.0 | 0.4 | 82 | $+3.09 | 2 |
| ('98-99c', 8) | 142 | 1 | 7.0 | 1.6 | 79 | $+4.61 | 6 |
| ('98-99c', 9) | 28 | 3 | 107.1 | 0.3 | 76 | $-24.28 | 5 |
| ('99-99.5c', 4) | 511 | 0 | 0.0 | 3.3 | 86 | $+13.16 | 8 |
| ('99-99.5c', 5) | 223 | 0 | 0.0 | 1.4 | 83 | $+7.02 | 5 |
| ('99-99.5c', 6) | 184 | 1 | 5.4 | 1.1 | 79 | $+0.52 | 4 |
| ('99-99.5c', 7) | 95 | 0 | 0.0 | 0.6 | 87 | $+4.30 | 2 |
| ('99-99.5c', 8) | 326 | 0 | 0.0 | 2.1 | 81 | $+16.30 | 6 |
| ('99-99.5c', 9) | 59 | 0 | 0.0 | 0.4 | 88 | $+3.47 | 4 |
| ('99.5c+', 4) | 908 | 1 | 1.1 | 2.0 | 62 | $+3.86 | 8 |
| ('99.5c+', 5) | 348 | 1 | 2.9 | 0.8 | 62 | $-1.11 | 6 |
| ('99.5c+', 6) | 319 | 0 | 0.0 | 0.7 | 59 | $+4.00 | 4 |
| ('99.5c+', 7) | 158 | 0 | 0.0 | 0.3 | 59 | $+2.19 | 3 |
| ('99.5c+', 8) | 636 | 0 | 0.0 | 1.2 | 57 | $+9.92 | 7 |
| ('99.5c+', 9) | 104 | 0 | 0.0 | 0.2 | 57 | $+1.85 | 2 |
| ('under 98c', 4) | 51 | 1 | 19.6 | 1.4 | 88 | $+1.45 | 8 |
| ('under 98c', 5) | 38 | 1 | 26.3 | 0.9 | 86 | $-0.45 | 4 |
| ('under 98c', 6) | 11 | 0 | 0.0 | 0.2 | 73 | $+1.32 | 3 |
| ('under 98c', 7) | 5 | 0 | 0.0 | 0.1 | 80 | $+0.74 | 2 |
| ('under 98c', 8) | 15 | 0 | 0.0 | 0.3 | 73 | $+2.37 | 4 |
| ('under 98c', 9) | 12 | 0 | 0.0 | 0.2 | 58 | $+1.85 | 3 |

### Coin

| group | bids | lost | lost per 1,000 | losses its wins paid for | winners filled (of 100) | P&L | days |
|---|---|---|---|---|---|---|---|
| KXBNB15M | 638 | 0 | 0.0 | 3.1 | 74 | $+17.62 | 21 |
| KXBTC15M | 643 | 1 | 1.6 | 4.0 | 70 | $+17.05 | 21 |
| KXDOGE15M | 687 | 2 | 2.9 | 3.8 | 74 | $+8.66 | 21 |
| KXETH15M | 580 | 2 | 3.4 | 2.4 | 64 | $+5.19 | 21 |
| KXHYPE15M | 718 | 3 | 4.2 | 3.9 | 71 | $+0.54 | 21 |
| KXSOL15M | 644 | 1 | 1.6 | 3.0 | 67 | $+8.32 | 21 |
| KXXRP15M | 662 | 0 | 0.0 | 3.2 | 68 | $+17.85 | 21 |

### Day by day

| day (UTC) | bids | lost | P&L |
|---|---|---|---|
| 2026-11-23 | 237 | 1 | $+1.16 |
| 2026-11-24 | 228 | 0 | $+5.28 |
| 2026-11-25 | 212 | 1 | $+0.41 |
| 2026-11-26 | 160 | 0 | $+3.52 |
| 2026-11-27 | 208 | 0 | $+4.30 |
| 2026-11-28 | 196 | 0 | $+4.25 |
| 2026-11-29 | 230 | 0 | $+5.01 |
| 2026-11-30 | 202 | 0 | $+3.90 |
| 2026-12-01 | 204 | 0 | $+5.11 |
| 2026-12-02 | 214 | 0 | $+5.14 |
| 2026-12-03 | 201 | 1 | $+0.17 |
| 2026-12-04 | 262 | 0 | $+7.89 |
| 2026-12-05 | 296 | 0 | $+9.50 |
| 2026-12-06 | 247 | 1 | $+2.31 |
| 2026-12-07 | 275 | 1 | $+1.17 |
| 2026-12-08 | 196 | 1 | $-1.70 |
| 2026-12-09 | 240 | 1 | $-0.12 |
| 2026-12-10 | 174 | 0 | $+7.04 |
| 2026-12-11 | 234 | 0 | $+8.27 |
| 2026-12-12 | 182 | 2 | $-2.78 |
| 2026-12-13 | 174 | 0 | $+5.40 |
