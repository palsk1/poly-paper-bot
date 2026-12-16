# Kalshi GPU rental price bets (16 Dec 2026)

Tool: `gpu.py` (probe `nfx_gpu_look`, `nfx_gpu_fetch`; then `python3 store.py pull bt_cache/nf/gpu && python3 gpu.py run` offline).
Asked by Jan (16 Dec, a screenshot of Kalshi's "AI compute" page): "Research this extensively". The Polymarket side was dug on
27 Nov (`gpurent.py`, `backtest/gpurent.md`, too early, re-check Jan-Feb).

## In short

**Nothing to trade, and no lead that holds up. Dropped for now, no track. Free re-check if Kalshi lists GPU bets again.**

1. **Kalshi closed every GPU bet.** New weekly rounds stopped after 9 Oct. On 7 Dec about 22:00 UTC Kalshi closed everything
   still open (H100, H200, B200, A100, RTX 5090, plus memory-chip and AI-token bets, some meant to run to May 2027) and paid each
   at its last price ("scalar": "H100 average above $3.50 in May 2027" paid 30c). The US regulator (CFTC) is still deciding
   on bets like these; news says Kalshi wants to bring GPU rental bets back first, early 2027 at the soonest.
2. **What there was (March to early December 2026):** 2,367 settled bets on 5 chips, 8.2 million contracts traded. Weekly
   rungs ("H100 above $2.75 at 4 PM New York on Friday?"), month-end value, monthly average, "hit by quarter / year end".
   Settled on the Ornn Compute Price Index (dollars per GPU-hour, from real rental deals).
3. **The outside number is free, but only once a day.** Kalshi itself serves Ornn's daily number for every GPU event
   (`/live_data/events/<event>`, no key; back to 27 Feb), the same values as Ornn's free 3-month file. The hourly number the
   weekly bets settle on is paid (Ornn's paid plan). The free daily number matched the weekly settle value within 5c on
   196 of 218 rounds, so there is no "see it first" trick with free data.
4. **Thin:** median gap between buy and sell price 4c, but 1 in 5 quotes had a gap of 25c or more, and 45 in 100 looks had no
   trade in the day around them. A busy rung traded about 270 contracts (about $100-150) in two days.
5. **The price vs a plain guess** (newest free daily value + how much the index really moved over that many days before):
   on fairly quoted rungs the guess is a hair better 1-2 weeks out, the price is better in the last day.
6. **Best rule found: buy Yes where the guess is 10c+ above the asking price** (gap 10c or less, traded that day):
   +$49.10 per $100 on 179 bets, exam "Ahead, but could be luck". But **5 events made all of it** (without them +$41 in
   total), **the first half made +$1,041 and the second half lost $162** (Aug-Oct all behind), and the wins are long shots
   during two fast price runs (B200 from $5 to $7.24 in a week in July, H100 in April). Buying where the guess is 10c+
   *below* lost (-$26 per $100). Nothing to build.

## Rough guesses (if it ever comes back)

- **Most it could make on an average day:** under $1 a day (fewer than 1 fitting bet a day over 7 months, at $10).
- **Money in the account:** $50-150 (weekly bets lock money up to 2 weeks, monthly ones up to a month).
- **Where it stops growing:** about $20-30 a bet (a busy rung trades about $100-150 in two days).
- **A bad day:** one round's rungs go wrong together, about -$30 to -$50 at $10 bets.
- **Smallest bet that works:** $1 (1 contract), Kalshi fee about 2c a contract at 50c.

## What was listed (settled with a yes / no result)

| chip | kind | markets | yes | events | contracts | first close | last close |
|---|---|---|---|---|---|---|---|
| A100 SXM4 | hit by year end (MAX) | 9 | 9 | 1 | 1,578 | 2026-06-22 | 2026-06-22 |
| A100 SXM4 | month-end value (MON) | 200 | 137 | 6 | 81,095 | 2026-04-01 | 2026-08-31 |
| A100 SXM4 | monthly average (MS) | 35 | 13 | 5 | 130,174 | 2026-07-31 | 2026-12-01 |
| A100 SXM4 | hit by quarter end (Q) | 20 | 11 | 1 | 13,457 | 2026-06-22 | 2026-07-01 |
| A100 SXM4 | weekly (old) (W) | 24 | 11 | 24 | 54,761 | 2026-03-27 | 2026-09-04 |
| A100 SXM4 | weekly rungs (WS) | 132 | 68 | 15 | 687,840 | 2026-07-03 | 2026-10-09 |
| B200 | hit by year end (MAX) | 17 | 17 | 1 | 66,529 | 2026-06-22 | 2026-07-19 |
| B200 | month-end value (MON) | 180 | 157 | 5 | 233,524 | 2026-04-01 | 2026-08-31 |
| B200 | monthly average (MS) | 84 | 53 | 6 | 275,106 | 2026-06-30 | 2026-12-01 |
| B200 | hit by quarter end (Q) | 20 | 15 | 1 | 352,043 | 2026-06-22 | 2026-07-01 |
| B200 | weekly (old) (W) | 24 | 14 | 24 | 37,156 | 2026-03-27 | 2026-09-04 |
| B200 | weekly rungs (WS) | 227 | 126 | 17 | 688,435 | 2026-06-19 | 2026-10-09 |
| H100 SXM | hit by year end (MAX) | 14 | 14 | 1 | 2,245 | 2026-06-22 | 2026-06-22 |
| H100 SXM | month-end value (MON) | 160 | 140 | 5 | 402,734 | 2026-04-01 | 2026-08-31 |
| H100 SXM | monthly average (MS) | 45 | 20 | 5 | 288,637 | 2026-07-31 | 2026-12-01 |
| H100 SXM | hit by quarter end (Q) | 20 | 16 | 1 | 31,539 | 2026-06-22 | 2026-07-01 |
| H100 SXM | weekly (old) (W) | 24 | 15 | 24 | 72,327 | 2026-03-27 | 2026-09-04 |
| H100 SXM | weekly rungs (WS) | 162 | 83 | 15 | 528,649 | 2026-07-03 | 2026-10-09 |
| H200 | hit by year end (MAX) | 16 | 16 | 1 | 66,950 | 2026-06-22 | 2026-08-07 |
| H200 | month-end value (MON) | 200 | 158 | 5 | 106,718 | 2026-04-01 | 2026-08-31 |
| H200 | monthly average (MS) | 76 | 46 | 6 | 559,997 | 2026-06-30 | 2026-12-01 |
| H200 | hit by quarter end (Q) | 20 | 16 | 1 | 641,626 | 2026-06-30 | 2026-07-01 |
| H200 | weekly (old) (W) | 23 | 15 | 23 | 44,405 | 2026-04-03 | 2026-09-04 |
| H200 | weekly rungs (WS) | 181 | 106 | 17 | 744,605 | 2026-06-19 | 2026-10-09 |
| RTX 5090 | hit by year end (MAX) | 9 | 9 | 1 | 11,243 | 2026-06-22 | 2026-06-22 |
| RTX 5090 | month-end value (MON) | 159 | 102 | 5 | 169,708 | 2026-04-01 | 2026-08-31 |
| RTX 5090 | monthly average (MS) | 47 | 10 | 6 | 413,462 | 2026-06-30 | 2026-12-01 |
| RTX 5090 | hit by quarter end (Q) | 18 | 13 | 1 | 86,396 | 2026-06-22 | 2026-07-01 |
| RTX 5090 | weekly (old) (W) | 24 | 10 | 24 | 47,547 | 2026-03-27 | 2026-09-04 |
| RTX 5090 | weekly rungs (WS) | 197 | 93 | 17 | 1,354,221 | 2026-06-19 | 2026-10-09 |

## The plain guess vs the price

Forecast score, lower is better (0 = always right). "Gap 10c or less" = only looks where buy and sell prices were within 10c.

| hours left | price score | guess score | looks |
|---|---|---|---|
| 336 (gap 10c or less) | 0.093 | 0.085 | 836 |
| 336 | 0.104 | 0.088 | 1079 |
| 168 (gap 10c or less) | 0.051 | 0.047 | 787 |
| 168 | 0.098 | 0.059 | 1256 |
| 72 (gap 10c or less) | 0.038 | 0.037 | 948 |
| 72 | 0.087 | 0.056 | 1470 |
| 24 (gap 10c or less) | 0.017 | 0.022 | 1124 |
| 24 | 0.052 | 0.034 | 1544 |
| 6 (gap 10c or less) | 0.006 | 0.011 | 1232 |
| 6 | 0.027 | 0.017 | 1602 |

## Rules tested

$10 a bet, the asking price (Yes) or 1 minus the bid (No) at the hourly quote, + 1c, + Kalshi's fee, one bet per market at its
first look that fits (looks at 14 days, 7 days, 3 days, 24 hours and 6 hours before the close). Counted by event (all rungs of
one round win and lose together). 26 versions tried.

| rule | bets | won | events | P&L | per $100 | exam |
|---|---|---|---|---|---|---|
| guess 10c+ above the ask: buy Yes | 274 | 194 | 105 | $+890.14 | $+32.49 | Ahead, but could be luck |
| same, gap 10c or less | 235 | 171 | 88 | $+1094.72 | $+46.58 | Ahead, but could be luck |
| same, gap 10c or less, traded that day | 179 | 126 | 87 | $+878.84 | $+49.10 | Ahead, but could be luck |
| same, weekly rungs only | 90 | 63 | 49 | $+316.10 | $+35.12 | Ahead, but could be luck |
| same, month-end only | 69 | 50 | 18 | $+550.08 | $+79.72 | Ahead, but could be luck |
| same, 3+ days out | 146 | 113 | 70 | $+897.12 | $+61.45 | Ahead, but could be luck |
| same, under 3 days | 49 | 21 | 40 | $-60.62 | $-12.37 | Behind, but could be bad luck |
| guess 10c+ below the bid: buy No, gap 10c or less, traded | 115 | 44 | 74 | $-303.99 | $-26.43 | Behind, but could be bad luck |
| guess 10c+ below the bid: buy No | 153 | 59 | 92 | $-456.95 | $-29.87 | Losing |
| guess 20c+ off, either side | 177 | 102 | 81 | $+136.40 | $+7.71 | Ahead, but could be luck |
| guess 10c+ off, last 24 h only | 150 | 65 | 100 | $-296.68 | $-19.78 | Behind, but could be bad luck |
| always Yes (first look) | 1234 | 560 | 247 | $-2405.75 | $-19.50 | Behind, but could be bad luck |
| always No (first look) | 1614 | 357 | 250 | $-11463.31 | $-71.02 | Losing |
| Yes at 2-15c, 3 days out | 283 | 4 | 110 | $-2374.91 | $-83.92 | Losing |
| No where Yes is 2-15c, 3 days out | 205 | 118 | 103 | $-810.58 | $-39.54 | Losing |
| Yes at 15-40c, 3 days out | 107 | 21 | 80 | $-331.13 | $-30.95 | Losing |
| No where Yes is 15-40c, 3 days out | 117 | 60 | 80 | $-384.78 | $-32.89 | Losing |
| Yes at 40-60c, 3 days out | 90 | 47 | 70 | $-5.15 | $-0.57 | Behind, but could be bad luck |
| No where Yes is 40-60c, 3 days out | 109 | 24 | 77 | $-636.70 | $-58.41 | Losing |
| Yes at 60-85c, 3 days out | 114 | 97 | 75 | $+155.42 | $+13.63 | Promising, needs more bets |
| No where Yes is 60-85c, 3 days out | 163 | 8 | 85 | $-1339.39 | $-82.17 | Losing |
| Yes at 85-98c, 3 days out | 253 | 226 | 99 | $-140.52 | $-5.55 | Losing |
| No where Yes is 85-98c, 3 days out | 313 | 2 | 103 | $-2953.63 | $-94.37 | Losing |
| always No, weekly rungs, 3 days out | 442 | 86 | 76 | $-3272.79 | $-74.05 | Losing |
| always No, month-end value, 3 days out | 447 | 69 | 24 | $-3475.54 | $-77.75 | Losing |
| always No, monthly average, 3 days out | 132 | 3 | 28 | $-1283.44 | $-97.23 | Losing |

Price bands and "always No" lose everywhere: buying Yes at 2-15c won 4 times in 283, buying No where Yes sat at 85-98c won 2 of
313. Rungs with a wide gap look like easy No bets but the buyer pays the far side.

## The best rule split up

by chip: A100 SXM4 33 bets $+162; B200 38 bets $+145; H100 SXM 40 bets $+278; H200 48 bets $+263; RTX 5090 20 bets $+32
by settle month: 2026-03 2 bets $+6; 2026-04 24 bets $+220; 2026-05 14 bets $+401; 2026-06 2 bets $-9; 2026-07 44 bets $+404; 2026-08 80 bets $-95; 2026-09 11 bets $-42; 2026-10 2 bets $-5
by price paid: 0-9c 15 bets $+345; 10-19c 9 bets $+127; 20-29c 9 bets $+29; 30-39c 7 bets $+15; 40-49c 22 bets $+126; 50-59c 23 bets $+55; 60-69c 41 bets $+68; 70-79c 28 bets $+71; 80-89c 25 bets $+43
best events: KXB200WS-26JUL17 $+246, KXH100MON-26APR30 $+238, KXH200MON-26MAR31 $+161, KXA100MON-26APR30 $+149, KXA100MON-26MAR31 $+43, KXH100WS-26JUL10 $+37, KXH200MON-26JUL31 $+29, KXRTX5090W-26APR10 $+28
worst events: KXB200WS-26JUL31 $-20, KXH100MON-26JUL31 $-20, KXH100MON-26AUG31 $-20, KXB200WS-26AUG07 $-26, KXH100MON-26MAR31 $-35
total $+879; without the best 5 events $+41
first half: 84 bets $+1041 ($+123.88 per $100)
second half: 95 bets $-162 ($-17.02 per $100)

## How jumpy the daily index is

- 1 day(s): middle move 1.5 in 100, 1 in 10 moves bigger than 6.1 in 100 (1704 moves)
- 3 day(s): middle move 2.8 in 100, 1 in 10 moves bigger than 12.0 in 100 (1690 moves)
- 7 day(s): middle move 4.3 in 100, 1 in 10 moves bigger than 17.3 in 100 (1662 moves)

So a weekly rung is a real bet on a jumpy number: a 10 in 100 move in a week is common, and the price is about right on it.

## Traps (for the next dig)

- **`bt_cache/nf/gpu/` is shared with `gpurent.py`:** this dig's files start with `k` (`kmarkets`, `ktapes`, `klive`, `kornn`).
- **Kalshi's daily points sit at 20:00-21:00 UTC; Ornn's file at 04:00 UTC** of the same date. Same value, same date (checked:
  zero gap on every overlapping day). We count a day's value as known only from the next day 06:00 UTC (`gpurent.known`).
- **Scalar results:** the bets closed on 7 Dec settled at a price, not yes / no; `gpu.py` leaves them out.
- **Early-month values come from Kalshi's copy, after any revisions.** The H100 April / March wins sit in the first months,
  where Ornn may have revised numbers; one more reason not to trust the first half.
- **`expiration_value` is text** ("$1.02", "Yes"), not a number.

## Next

Nothing to run until Kalshi lists GPU bets again. If it does: `python3 gpu.py look` (probe `nfx_gpu_look`) shows what is open,
`nfx_gpu_fetch` + `gpu.py run` re-scores the same rules on the new rounds (fixed rule: Yes where the guess is 10c+ over the ask,
gap 10c or less, traded that day, 3+ days out). The Polymarket monthly GPU bets re-check stays in Jan-Feb (`backtest/gpurent.md`).
