# Is December a rough time for the Kalshi crypto bid? (14 Dec 2026)

Jan asked (14 Dec, after the real bot lost Bitcoin, ETH and SOL in one round): "Is this normally a rough crypto
period? Check history. I'm not talking events, I'm talking recurring human psychology." Tool: `seasonal.py`.

## How it was checked

- Binance 1-minute prices, Jan 2018 to 13 Dec 2026, six coins (Bitcoin, ETH, SOL, XRP, DOGE, BNB). About
  1.7 million made-up 15-minute windows on the quarter hour, like Kalshi's.
- At every whole minute with 10 down to 1 minutes left, the real bot's cushion (same formula as `bot.kmaker_z`:
  distance from the start price, in "usual moves until the close", from the last hour's 1-minute moves). The first
  look at 2.3 or more is a "signal". A "flip" is a signal whose window still ends on the other side.
- About 1.05 million signals. On Binance minutes about 10 in 1,000 flip. The real bot loses far fewer (1-4 in
  1,000), because it also needs a 95c+ price, the dollar-gap check and Kalshi's smoothed settle number. So read the
  numbers here as "more or fewer than usual", not as the bot's own loss rate.

## What it found

- **December is not a rough month.** Dec: 9.6 flips per 1,000. The year as a whole: 10.1. 1-14 Dec: 9.1, 15-23 Dec:
  9.0, so the first three weeks of December are slightly CALMER than usual. Year by year, 1-14 Dec was worse than the
  rest of its year in 4 of 9 years and better in 5: a coin toss.
- **Christmas to New Year (24 Dec-1 Jan) is a bit worse on average: 11.6 per 1,000, about 1 more flip per 6 usual
  ones.** But it was worse in only 4 of 8 winters (clearly in 2019, 2021 and 2025, a little in 2022; even in 2018 and
  2024; better in 2020 and 2023). Not reliable. 2-14 Jan: 10.5, normal.
- **Plain jumpiness doesn't decide flips.** January is the jumpiest month (1-minute moves 20% bigger), yet its flip
  rate is normal. The cushion is measured in "usual moves", so on a jumpy day the bot already wants a bigger gap.
  What hurts is a SURPRISE: a calm hour followed by a sudden move.
- **Single weeks swing a lot anyway.** Over 466 weeks the middle week had 9.6 flips per 1,000, a calm fifth under 6.8,
  a rough fifth over 13.4. The last few weeks: 30 Nov-6 Dec 3.6 (very calm), 7-13 Dec 15.3 (rough, about the worst
  tenth). The real bot saw the same thing: smooth until 5 Dec, rough since 6 Dec.
- **Rough weeks come in short runs.** After a week at 1.6x its usual flips or more, the next week ran about 1.36x
  usual on average; after a calm week, 0.91x. So the week ahead may still be a bit rough, then it fades. That is
  ordinary clustering, not the calendar.
- No "week of the year" stands out beyond what luck gives: the 52 weekly rows go from 7.7 to 11.9, the range one
  expects from noise.

## What it means for the bot

No season to dodge. Pausing in December would skip calm weeks too. The only calendar hint is Christmas week, and it
holds in half the years, so it isn't worth a rule. The real risk is a run of rough weeks, which the 2-losses-a-day
pause already limits. Nothing changed.

<!-- tables -->

## Whole history

|  | signals | flips per 1,000 (all) | with 5-10 min left | with 1-4 min left | usual 1-min move (cents per $100) |
|---|---|---|---|---|---|
| all coins, all years | 1,053,214 | 10.05 | 17.12 | 8.54 | 10.0 |

## By coin

| coin | signals | flips per 1,000 (all) | with 5-10 min left | with 1-4 min left | usual 1-min move (cents per $100) |
|---|---|---|---|---|---|
| BTCUSDT | 193,125 | 10.81 | 21.12 | 8.61 | 7.0 |
| ETHUSDT | 195,679 | 9.99 | 18.03 | 8.21 | 9.0 |
| SOLUSDT | 139,339 | 8.52 | 14.09 | 7.33 | 13.1 |
| XRPUSDT | 183,933 | 9.23 | 15.24 | 7.94 | 10.3 |
| DOGEUSDT | 154,034 | 11.48 | 16.88 | 10.36 | 12.3 |
| BNBUSDT | 187,104 | 10.08 | 16.29 | 8.78 | 9.6 |

## By month (all years)

| month | signals | flips per 1,000 (all) | with 5-10 min left | with 1-4 min left | usual 1-min move (cents per $100) |
|---|---|---|---|---|---|
| Jan | 88,881 | 10.53 | 18.07 | 8.90 | 11.8 |
| Feb | 81,471 | 9.78 | 18.32 | 7.91 | 11.8 |
| Mar | 86,911 | 9.93 | 16.83 | 8.47 | 11.0 |
| Apr | 84,333 | 10.04 | 16.09 | 8.76 | 10.2 |
| May | 87,901 | 9.62 | 16.12 | 8.25 | 11.0 |
| Jun | 85,683 | 9.92 | 16.24 | 8.58 | 9.6 |
| Jul | 89,276 | 10.79 | 18.90 | 9.08 | 8.8 |
| Aug | 92,360 | 10.26 | 18.11 | 8.58 | 8.9 |
| Sep | 90,035 | 10.70 | 18.16 | 9.11 | 9.1 |
| Oct | 90,313 | 9.77 | 16.48 | 8.37 | 7.9 |
| Nov | 90,335 | 9.53 | 16.17 | 8.08 | 10.7 |
| Dec | 85,715 | 9.61 | 15.79 | 8.30 | 9.8 |

## Holiday stretches (all years)

| stretch | signals | flips per 1,000 (all) | with 5-10 min left | with 1-4 min left | usual 1-min move (cents per $100) |
|---|---|---|---|---|---|
| 1-14 Dec | 41,200 | 9.05 | 14.71 | 7.87 | 9.8 |
| 15-23 Dec | 23,966 | 8.97 | 13.80 | 7.92 | 10.2 |
| 24 Dec-1 Jan | 23,331 | 11.62 | 20.22 | 9.81 | 9.1 |
| 2-14 Jan | 37,499 | 10.53 | 19.43 | 8.60 | 12.1 |
| rest of year | 927,218 | 10.06 | 17.14 | 8.55 | 10.0 |

## By calendar week (all years; week 52 includes 53)

| week | signals | flips per 1,000 (all) | with 5-10 min left | with 1-4 min left | usual 1-min move (cents per $100) |
|---|---|---|---|---|---|
| 1 | 19,847 | 10.83 | 18.62 | 9.14 | 11.0 |
| 2 | 20,274 | 10.51 | 19.04 | 8.65 | 12.0 |
| 3 | 20,170 | 11.11 | 17.21 | 9.75 | 12.3 |
| 4 | 19,716 | 10.50 | 18.35 | 8.88 | 12.1 |
| 5 | 20,315 | 10.93 | 19.57 | 9.02 | 11.3 |
| 6 | 20,220 | 11.82 | 22.67 | 9.42 | 12.6 |
| 7 | 20,260 | 8.88 | 15.05 | 7.56 | 10.5 |
| 8 | 20,062 | 7.73 | 13.75 | 6.39 | 11.7 |
| 9 | 19,711 | 8.93 | 17.06 | 7.16 | 10.8 |
| 10 | 19,439 | 10.65 | 18.85 | 8.91 | 11.0 |
| 11 | 19,484 | 9.91 | 17.91 | 8.24 | 12.6 |
| 12 | 19,768 | 9.36 | 15.44 | 8.08 | 11.2 |
| 13 | 19,991 | 10.05 | 16.03 | 8.73 | 9.5 |
| 14 | 19,807 | 9.95 | 14.35 | 9.01 | 10.2 |
| 15 | 19,898 | 10.30 | 16.80 | 8.88 | 11.4 |
| 16 | 19,476 | 9.29 | 15.85 | 7.90 | 10.9 |
| 17 | 19,576 | 10.32 | 18.51 | 8.63 | 9.0 |
| 18 | 19,520 | 9.22 | 15.10 | 8.02 | 9.0 |
| 19 | 20,334 | 9.34 | 17.53 | 7.62 | 12.3 |
| 20 | 19,879 | 10.16 | 16.84 | 8.73 | 13.3 |
| 21 | 19,587 | 9.85 | 15.03 | 8.74 | 10.4 |
| 22 | 19,680 | 10.21 | 14.99 | 9.19 | 8.6 |
| 23 | 20,092 | 9.11 | 14.30 | 7.99 | 9.4 |
| 24 | 19,869 | 9.51 | 15.78 | 8.24 | 9.9 |
| 25 | 20,494 | 11.03 | 17.06 | 9.73 | 10.3 |
| 26 | 19,566 | 10.48 | 19.37 | 8.57 | 8.9 |
| 27 | 19,685 | 9.45 | 12.52 | 8.80 | 8.1 |
| 28 | 20,202 | 11.88 | 22.67 | 9.60 | 9.1 |
| 29 | 20,688 | 9.96 | 17.56 | 8.33 | 9.5 |
| 30 | 20,254 | 11.21 | 19.92 | 9.41 | 8.7 |
| 31 | 20,507 | 8.92 | 16.66 | 7.28 | 8.5 |
| 32 | 20,477 | 11.67 | 23.76 | 9.11 | 9.0 |
| 33 | 21,035 | 11.03 | 19.75 | 9.14 | 9.6 |
| 34 | 21,022 | 10.56 | 17.44 | 9.02 | 8.8 |
| 35 | 20,968 | 9.25 | 13.70 | 8.34 | 8.2 |
| 36 | 20,781 | 10.88 | 18.86 | 9.20 | 9.5 |
| 37 | 20,956 | 11.26 | 18.26 | 9.78 | 8.5 |
| 38 | 21,139 | 10.08 | 17.53 | 8.49 | 9.6 |
| 39 | 21,011 | 10.14 | 18.00 | 8.48 | 9.1 |
| 40 | 20,514 | 10.38 | 14.84 | 9.47 | 7.6 |
| 41 | 20,399 | 9.80 | 20.28 | 7.56 | 7.6 |
| 42 | 20,379 | 9.23 | 13.71 | 8.29 | 7.7 |
| 43 | 20,287 | 11.09 | 21.24 | 9.05 | 8.4 |
| 44 | 20,783 | 9.48 | 12.63 | 8.79 | 8.1 |
| 45 | 20,943 | 10.50 | 16.09 | 9.27 | 10.8 |
| 46 | 20,787 | 9.77 | 18.47 | 7.89 | 10.6 |
| 47 | 21,693 | 8.44 | 17.96 | 6.28 | 11.2 |
| 48 | 21,004 | 8.71 | 11.41 | 8.14 | 11.1 |
| 49 | 20,907 | 7.94 | 12.78 | 6.91 | 10.5 |
| 50 | 20,693 | 10.15 | 18.77 | 8.38 | 8.9 |
| 51 | 18,621 | 10.31 | 16.32 | 9.01 | 9.8 |
| 52 | 20,444 | 10.37 | 17.65 | 8.83 | 11.1 |

## Each year: 1-14 Dec against the rest of that year

| year | 1-14 Dec flips per 1,000 | rest of year | 1-14 Dec move | rest move |
|---|---|---|---|---|
| 2018 | 10.11 (3,166) | 9.88 | 13.2 | 13.8 |
| 2019 | 17.00 (3,471) | 13.80 | 7.3 | 9.1 |
| 2020 | 8.42 (4,872) | 14.69 | 11.3 | 11.5 |
| 2021 | 6.62 (5,133) | 10.24 | 13.3 | 16.4 |
| 2022 | 7.07 (4,670) | 8.94 | 6.0 | 10.3 |
| 2023 | 8.80 (5,116) | 7.86 | 8.4 | 6.8 |
| 2024 | 9.04 (5,420) | 8.30 | 11.9 | 8.7 |
| 2025 | 7.21 (4,857) | 8.82 | 7.2 | 8.3 |
| 2026 | 10.01 (4,495) | 10.22 | 10.8 | 6.5 |

## Each winter: holiday stretches by year

| winter | 1-14 Dec | 15-23 Dec | 24 Dec-1 Jan | 2-14 Jan | rest of that year |
|---|---|---|---|---|---|
| 2017 | - | - | - | 9.90 | - |
| 2018 | 10.11 | 7.12 | 10.01 | 9.33 | 10.02 |
| 2019 | 17.00 | 15.19 | 22.74 | 19.14 | 13.66 |
| 2020 | 8.42 | 10.68 | 12.96 | 11.76 | 14.70 |
| 2021 | 6.62 | 6.46 | 13.43 | 8.04 | 10.15 |
| 2022 | 7.07 | 9.25 | 9.90 | 8.71 | 8.96 |
| 2023 | 8.80 | 6.40 | 7.06 | 8.41 | 7.90 |
| 2024 | 9.04 | 9.00 | 8.20 | 10.84 | 8.25 |
| 2025 | 7.21 | 9.21 | 11.07 | 10.03 | 8.68 |
| 2026 | 10.01 | - | - | - | 10.25 |

## By year

| year | signals | flips per 1,000 (all) | with 5-10 min left | with 1-4 min left | usual 1-min move (cents per $100) |
|---|---|---|---|---|---|
| 2018 | 68,481 | 9.89 | 14.26 | 9.02 | 13.8 |
| 2019 | 89,254 | 13.93 | 24.62 | 11.74 | 9.1 |
| 2020 | 108,941 | 14.41 | 20.22 | 13.24 | 11.5 |
| 2021 | 131,877 | 10.10 | 16.83 | 8.68 | 16.2 |
| 2022 | 129,064 | 8.87 | 17.38 | 7.08 | 10.1 |
| 2023 | 128,694 | 7.89 | 15.22 | 6.39 | 6.9 |
| 2024 | 136,815 | 8.33 | 15.87 | 6.64 | 8.8 |
| 2025 | 138,135 | 8.77 | 15.32 | 7.30 | 8.2 |
| 2026 | 121,953 | 10.22 | 16.25 | 8.83 | 6.7 |

## How much single weeks swing anyway

466 weeks (one coin pool, 300+ signals): middle 9.64 flips per 1,000, quiet fifth below 6.82, rough fifth above 13.38, worst tenth above 16.31.

Last weeks in the data: 2026-w43 12.89 (2,249), 2026-w44 4.55 (2,418), 2026-w45 8.32 (2,524), 2026-w46 17.95 (2,451), 2026-w47 10.23 (2,444), 2026-w48 9.45 (2,223), 2026-w49 3.56 (2,527), 2026-w50 15.33 (2,349)


## Do rough weeks come in runs?

Each week (all coins) against its own last 13 weeks, and the week after it against the same yardstick.

| this week vs usual | weeks | next week vs usual |
|---|---|---|
| under 0.7x (calm) | 79 | 0.91x |
| 0.7-1.3x (normal) | 294 | 1.00x |
| 1.3-1.6x | 61 | 1.12x |
| 1.6x or more (rough) | 22 | 1.36x |
