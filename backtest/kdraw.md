# Soccer draws on Kalshi (kdraw.py)

Generated 2026-11-30T14:43Z. Research only, paper only.

Games with a Tie market and hourly prices: 23918 (22109 before 10 Nov 2026 used here, 1809 from 10 Nov on kept unseen for soccer_draw's 21 Dec holdout). First game 2025-04-29. Skipped: {'shape': 483, 'no candles': 29}.

Leagues: 142. Biggest: KXMLSGAME 828, KXCLUBFGAME 730, KXEFLCHAMPIONSHIPGAME 594, KXLALIGAGAME 499, KXARGPREMDIVGAME 497, KXSERIEAGAME 490, KXEPLGAME 487, KXUECLGAME 428, KXBRASILEIROGAME 423, KXLIGUE1GAME 397, KXBUNDESLIGAGAME 389, KXSERIECGAME 389, KXUSLGAME 386, KXNCAAHOCKEYGAME 371, KXJLEAGUEGAME 370, KXNCAAMSOCCERGAME 364, KXUCLGAME 355, KXSAUDIPLGAME 341, KXLIGAMXGAME 336, KXLALIGA2GAME 334, KXDIMAYORGAME 331, KXEREDIVISIEGAME 327, KXLIGAPORTUGALGAME 326, KXBELGIANPLGAME 316, KXSUPERLIGGAME 314

Buy = Kalshi's real sell offer (hourly candle close) at that hour + Kalshi's fee, $10 a game, held to the result. Draw = full time (90 min + stoppage). One game = one bet.

**Verdict (30 Nov): dropped, no track.** Buying the draw on Kalshi loses about $9-10 per $100 at every time, price band and league group; the draw comes in about as often as Kalshi's middle price says, so the sell offer plus the fee is a pure cost. The waiting bid (no fee) is about even and fills mostly when the draw gets cheaper. Unlike Polymarket, the smaller leagues do not carry a profit here. League rows above $0 are 3-5 of 94 tried, the usual luck. **Traps:** 'busy game' (+$25) and 'thin game' (-$75) use the draw market's FINAL volume, which is high when the game stays level late (in-play trading), so they peek at the result; 'price rose / fell by kickoff' uses later prices. None of them can be bought.

## 1. Our Polymarket rule, copied to Kalshi (draw at 15-50c, 24 h before kickoff)

| What | Games | Draw won | Avg price | Per $100 | 90% luck range | 1st half / 2nd half |
|---|---|---|---|---|---|---|
| 24 h before, at the offer + fee | 18332 | 4684 | 27c | -9.57 | -11.49 to -7.66 | -8.44 / -10.71 |
| 24 h before, 1c more a share | 18332 | 4684 | 28c | -12.87 | -14.71 to -11.03 | -11.74 / -14.00 |
| 24 h before, 2c more a share | 18332 | 4684 | 29c | -15.90 | -17.68 to -14.13 | -14.80 / -17.00 |
| 6 h before | 19683 | 5029 | 26c | -7.42 | -9.31 to -5.53 | -6.03 / -8.81 |
| 1 h before | 19850 | 5089 | 26c | -6.64 | -8.54 to -4.75 | -5.92 / -7.37 |
| 24 h, offer-bid gap at most 3c | 12418 | 3184 | 26c | -6.33 | -8.74 to -3.93 | -5.79 / -6.88 |
| 24 h, waiting bid 1c above the best bid, no fee (fills when the offer later reaches our bid) | 5864 | 1449 | 25c | -1.22 | -5.00 to +2.56 | +3.14 / -5.59 |

## 2. Where it lives

### By draw price (24 h before)

| What | Games | Draw won | Avg price | Per $100 | 90% luck range | 1st half / 2nd half |
|---|---|---|---|---|---|---|
| 15-22c | 2345 | 399 | 19c | -13.79 | -20.30 to -7.28 | -14.78 / -12.80 |
| 22-27c | 5625 | 1344 | 24c | -7.22 | -10.86 to -3.58 | -5.89 / -8.56 |
| 27-32c | 7758 | 2145 | 29c | -8.61 | -11.37 to -5.84 | -7.19 / -10.02 |
| 32-50c | 2604 | 796 | 34c | -13.74 | -17.95 to -9.54 | -9.18 / -18.31 |

### Big leagues vs the rest (24 h before, 15-50c)

| What | Games | Draw won | Avg price | Per $100 | 90% luck range | 1st half / 2nd half |
|---|---|---|---|---|---|---|
| Big 7 (EPL, La Liga, Serie A, Bundesliga, Ligue 1, UCL, UEL) | 2699 | 658 | 26c | -10.32 | -15.42 to -5.21 | -9.02 / -11.61 |
| All other leagues | 15633 | 4026 | 27c | -9.44 | -11.51 to -7.38 | -9.36 / -9.53 |
| Other leagues, 22-32c | 11367 | 2958 | 27c | -8.38 | -10.78 to -5.98 | -8.08 / -8.68 |

### By league (24 h before, 15-50c, leagues with 40+ bets)

| What | Games | Draw won | Avg price | Per $100 | 90% luck range | 1st half / 2nd half |
|---|---|---|---|---|---|---|
| KXMLSGAME | 804 | 196 | 24c | -5.27 | -15.05 to +4.51 | -18.04 / +7.49 |
| KXEFLCHAMPIONSHIPGAME | 582 | 152 | 27c | -6.92 | -17.72 to +3.88 | -16.33 / +2.41 |
| KXSERIEAGAME | 476 | 114 | 27c | -16.86 | -28.29 to -5.42 | -1.72 / -31.99 |
| KXEPLGAME | 468 | 130 | 25c | +5.81 | -7.41 to +19.04 | +0.09 / +11.48 |
| KXARGPREMDIVGAME | 464 | 146 | 32c | -6.84 | -17.46 to +3.78 | -0.62 / -13.03 |
| KXLALIGAGAME | 459 | 122 | 27c | -8.31 | -20.29 to +3.67 | -7.67 / -8.95 |
| KXBRASILEIROGAME | 402 | 109 | 27c | -4.43 | -17.51 to +8.64 | -7.39 / -1.51 |
| KXLIGUE1GAME | 379 | 91 | 25c | -11.31 | -24.91 to +2.28 | -19.49 / -3.26 |
| KXSERIECGAME | 370 | 109 | 31c | -9.13 | -21.27 to +3.01 | -6.90 / -11.33 |
| KXUECLGAME | 369 | 95 | 25c | +1.53 | -13.69 to +16.75 | -21.06 / +23.94 |
| KXUSLGAME | 365 | 103 | 27c | +0.08 | -13.86 to +14.02 | +3.68 / -3.49 |
| KXBUNDESLIGAGAME | 355 | 85 | 25c | -10.18 | -24.37 to +4.01 | -16.75 / -3.65 |
| KXJLEAGUEGAME | 345 | 90 | 28c | -13.63 | -26.60 to -0.66 | -8.30 / -18.91 |
| KXLIGAMXGAME | 321 | 85 | 25c | +1.47 | -14.36 to +17.30 | -0.98 / +3.90 |
| KXLALIGA2GAME | 321 | 74 | 28c | -23.43 | -36.48 to -10.38 | -23.27 / -23.58 |
| KXBELGIANPLGAME | 309 | 70 | 27c | -19.19 | -33.47 to -4.91 | -17.03 / -21.32 |
| KXDIMAYORGAME | 308 | 89 | 28c | -0.77 | -15.85 to +14.32 | -13.11 / +11.54 |
| KXUCLGAME | 306 | 65 | 24c | -14.44 | -30.29 to +1.41 | -18.29 / -10.58 |
| KXSUPERLIGGAME | 292 | 74 | 26c | -9.62 | -24.88 to +5.63 | +10.44 / -29.68 |
| KXEREDIVISIEGAME | 291 | 84 | 24c | +15.75 | -2.09 to +33.59 | +18.09 / +13.46 |
| KXLIGAPORTUGALGAME | 277 | 74 | 27c | -8.97 | -24.13 to +6.18 | -11.42 / -6.54 |
| KXARGNACBGAME | 270 | 78 | 33c | -16.45 | -29.77 to -3.12 | -22.86 / -10.15 |
| KXSAUDIPLGAME | 261 | 69 | 24c | +3.09 | -14.83 to +21.02 | -2.43 / +8.49 |
| KXUELGAME | 256 | 51 | 25c | -25.04 | -40.70 to -9.39 | -34.13 / -15.98 |
| KXEKSTRAKLASAGAME | 251 | 62 | 28c | -16.02 | -31.52 to -0.52 | -14.88 / -17.15 |
| KXSERIEBGAME | 251 | 77 | 29c | -1.62 | -17.15 to +13.91 | -6.84 / +3.31 |
| KXECULPGAME | 246 | 57 | 29c | -21.93 | -37.12 to -6.74 | -31.96 / -11.93 |
| KXCHNSLGAME | 230 | 60 | 25c | +0.29 | -18.37 to +18.95 | -3.44 / +4.01 |
| KXURYPDGAME | 229 | 55 | 30c | -22.85 | -37.96 to -7.73 | -19.45 / -26.21 |
| KXSCOTTISHPREMGAME | 210 | 50 | 26c | -13.47 | -31.41 to +4.47 | -6.02 / -20.92 |
| KXNWSLGAME | 210 | 34 | 26c | -38.24 | -54.44 to -22.04 | -52.52 / -24.00 |
| KXBRASILEIROBGAME | 207 | 50 | 29c | -20.11 | -36.66 to -3.56 | -18.05 / -22.14 |
| KXBUNDESLIGA2GAME | 205 | 52 | 26c | -4.24 | -23.39 to +14.92 | -9.89 / +0.94 |
| KXPERLIGA1GAME | 205 | 48 | 26c | -16.44 | -34.29 to +1.42 | -10.60 / -22.21 |
| KXALLSVENSKANGAME | 204 | 49 | 25c | -10.47 | -29.25 to +8.30 | -0.21 / -20.72 |
| KXINTLFRIENDLYGAME | 202 | 64 | 26c | +12.64 | -6.91 to +32.20 | +6.38 / +18.91 |
| KXEFLL1GAME | 198 | 57 | 27c | -0.46 | -18.90 to +17.97 | -6.12 / +4.34 |
| KXKLEAGUEGAME | 196 | 68 | 28c | +16.82 | -2.23 to +35.86 | +11.96 / +21.57 |
| KXSWISSLEAGUEGAME | 192 | 46 | 26c | -13.34 | -31.91 to +5.23 | -5.69 / -20.80 |
| KXEGYPLGAME | 183 | 61 | 34c | -6.65 | -23.30 to +10.00 | +4.89 / -18.04 |
| KXENGNLGAME | 177 | 30 | 26c | -39.58 | -56.24 to -22.91 | -35.75 / -43.27 |
| KXAPFDDHGAME | 176 | 44 | 29c | -20.47 | -37.76 to -3.18 | -12.56 / -28.38 |
| KXSLGREECEGAME | 171 | 53 | 28c | +3.92 | -16.18 to +24.03 | +14.25 / -6.26 |
| KXCHLLDPGAME | 169 | 38 | 28c | -21.16 | -39.92 to -2.39 | -20.68 / -21.63 |
| KXCLUBFGAME | 167 | 35 | 29c | -24.22 | -43.65 to -4.80 | -20.12 / -28.27 |
| KXETTANGAME | 167 | 32 | 28c | -30.68 | -49.27 to -12.09 | -26.49 / -34.82 |
| KXVENFUTVEGAME | 162 | 49 | 30c | -5.40 | -24.18 to +13.38 | -16.78 / +5.95 |
| KXHNLGAME | 159 | 36 | 28c | -22.74 | -41.96 to -3.52 | -21.56 / -23.90 |
| KXELITESERIENGAME | 159 | 34 | 24c | -17.10 | -38.18 to +3.97 | -21.85 / -12.42 |
| KXDENSUPERLIGAGAME | 152 | 43 | 26c | +5.40 | -17.41 to +28.21 | +4.99 / +5.80 |
| KXCZEFLGAME | 145 | 30 | 27c | -22.32 | -43.59 to -1.05 | -40.86 / -4.04 |
| KXALEAGUEGAME | 144 | 44 | 26c | +14.00 | -9.91 to +37.91 | -16.50 / +44.47 |
| KXJ2LEAGUEGAME | 139 | 34 | 29c | -19.73 | -39.58 to +0.11 | -21.42 / -18.07 |
| KXBOLPDIVGAME | 127 | 32 | 25c | +1.72 | -24.55 to +27.99 | -0.26 / +3.68 |
| KXTFF1LIGGAME | 125 | 37 | 28c | -2.54 | -24.91 to +19.84 | +23.40 / -27.21 |
| KXLIGAEXPGAME | 124 | 29 | 26c | -9.08 | -33.97 to +15.81 | -24.51 / +6.30 |
| KXEERSTEDIVGAME | 121 | 25 | 24c | -19.64 | -43.51 to +4.23 | -52.40 / +11.51 |
| KXGER3LGAME | 118 | 27 | 26c | -15.94 | -39.53 to +7.65 | -23.54 / -8.35 |
| KXCONMEBOLSUDGAME | 114 | 33 | 27c | -3.40 | -27.24 to +20.45 | +7.04 / -13.80 |
| KXTHAIL1GAME | 103 | 24 | 28c | -23.84 | -46.78 to -0.91 | -3.08 / -44.24 |
| KXCONMEBOLLIBGAME | 103 | 29 | 28c | -4.83 | -30.59 to +20.94 | -26.03 / +15.85 |
| KXCANPLGAME | 98 | 26 | 26c | -0.49 | -28.50 to +27.53 | -2.59 / +1.62 |
| KXSVK2LGAME | 91 | 20 | 27c | -23.16 | -48.68 to +2.36 | -46.87 / +0.06 |
| KXAFCCLGAME | 90 | 25 | 26c | +4.38 | -25.68 to +34.43 | +15.68 / -5.50 |
| KXLIGUE2GAME | 90 | 23 | 29c | -17.64 | -42.29 to +7.01 | +20.28 / -55.53 |
| KXUEFANLGAME | 90 | 27 | 26c | +8.86 | -21.06 to +38.78 | +0.62 / +15.75 |
| KXEFLCUPGAME | 89 | 16 | 25c | -33.26 | -58.40 to -8.12 | -15.15 / -50.96 |
| KXBRASILEIROCGAME | 89 | 26 | 32c | -15.53 | -38.75 to +7.69 | -45.01 / +12.09 |
| KXAFCONGAME | 87 | 23 | 27c | -3.76 | -33.30 to +25.79 | -0.68 / -6.76 |
| KXWCGAME | 85 | 24 | 26c | +0.27 | -29.45 to +29.98 | -3.88 / +4.33 |
| KXISRNLGAME | 82 | 13 | 29c | -43.38 | -67.77 to -18.98 | -63.07 / -27.16 |
| KXFIFAGAME | 81 | 18 | 26c | -19.02 | -48.08 to +10.04 | -69.68 / +28.06 |
| KXK2LEAGUEGAME | 80 | 21 | 27c | -11.23 | -39.00 to +16.55 | +1.76 / -24.18 |
| KXCZEFNLGAME | 76 | 23 | 28c | +2.96 | -27.03 to +32.94 | +7.06 / -0.93 |
| KXCHNL1GAME | 75 | 17 | 29c | -26.97 | -52.90 to -1.05 | -29.70 / -24.32 |
| KXSRBSLGAME | 72 | 17 | 27c | -19.58 | -48.60 to +9.44 | -5.35 / -33.79 |
| KXIDNSLGAME | 72 | 18 | 27c | -11.98 | -42.44 to +18.48 | -10.47 / -13.49 |
| KXEWSLGAME | 70 | 14 | 24c | -20.92 | -53.13 to +11.28 | -7.27 / -34.55 |
| KXISRPLGAME | 67 | 13 | 25c | -24.59 | -56.73 to +7.55 | -48.00 / -1.86 |
| KXFACUPGAME | 65 | 13 | 24c | -24.29 | -56.01 to +7.43 | -7.70 / -40.32 |
| KXKNVBCUPGAME | 62 | 13 | 24c | -19.88 | -52.76 to +13.01 | -11.18 / -25.75 |
| KXUAEPLGAME | 62 | 14 | 26c | -15.95 | -48.99 to +17.09 | -7.09 / -24.81 |
| KXLEAGUESCUPGAME | 62 | 9 | 23c | -37.53 | -70.16 to -4.89 | -63.89 / -11.18 |
| KXCOPADELREYGAME | 58 | 20 | 27c | +27.13 | -11.54 to +65.79 | -15.72 / +69.88 |
| KXUCLWGAME | 58 | 21 | 24c | +45.14 | +2.12 to +88.16 | +8.83 / +81.42 |
| KXSVNPLGAME | 55 | 19 | 27c | +22.75 | -15.46 to +60.95 | -17.71 / +61.76 |
| KXTACAPORTGAME | 54 | 15 | 28c | -10.15 | -43.36 to +23.06 | +15.43 / -35.67 |
| KXCONCACAFNLGAME | 53 | 8 | 27c | -40.73 | -73.24 to -8.21 | -69.29 / -13.28 |
| KXCLUBWCGAME | 50 | 14 | 24c | +11.60 | -32.66 to +55.85 | +23.39 / +0.70 |
| KXCOPADOBRASILGAME | 45 | 14 | 29c | +3.95 | -34.83 to +42.73 | +34.85 / -25.63 |
| KXCOPPAITALIAGAME | 44 | 11 | 26c | -14.71 | -51.99 to +22.57 | +8.69 / -38.08 |
| KXTWEEDEDIVGAME | 44 | 10 | 31c | -26.09 | -60.72 to +8.54 | +32.33 / -66.65 |
| KXFINYLGAME | 43 | 11 | 25c | -1.70 | -45.11 to +41.70 | -33.28 / +28.37 |
| KXDFBPOKALGAME | 42 | 9 | 22c | -12.34 | -56.00 to +31.33 | +27.46 / -52.16 |

### By month (24 h before, 15-50c)

| What | Games | Draw won | Avg price | Per $100 | 90% luck range | 1st half / 2nd half |
|---|---|---|---|---|---|---|
| 2025-04 | 1 | 1 | 23c | +312.27 |  | +0.00 / +312.27 |
| 2025-05 | 25 | 4 | 25c | -43.18 | -87.01 to +0.65 | -40.16 / -45.98 |
| 2025-06 | 85 | 21 | 25c | -5.03 | -35.95 to +25.90 | +1.62 / -11.52 |
| 2025-07 | 82 | 18 | 24c | -14.34 | -44.18 to +15.50 | -30.94 / +0.71 |
| 2025-08 | 178 | 42 | 25c | -12.52 | -32.38 to +7.35 | -15.89 / -9.14 |
| 2025-09 | 227 | 60 | 26c | -3.79 | -21.61 to +14.03 | -23.83 / +15.41 |
| 2025-10 | 268 | 67 | 26c | -9.79 | -25.84 to +6.26 | -2.38 / -17.09 |
| 2025-11 | 565 | 137 | 27c | -12.64 | -23.57 to -1.70 | -10.61 / -14.64 |
| 2025-12 | 633 | 161 | 27c | -9.36 | -19.73 to +1.02 | -18.03 / -0.77 |
| 2026-01 | 743 | 200 | 27c | -5.65 | -15.25 to +3.95 | -1.81 / -9.46 |
| 2026-02 | 968 | 255 | 28c | -10.76 | -18.84 to -2.67 | -6.97 / -14.53 |
| 2026-03 | 1223 | 338 | 28c | -7.02 | -14.25 to +0.21 | -4.53 / -9.51 |
| 2026-04 | 1609 | 429 | 28c | -8.30 | -14.68 to -1.92 | -3.78 / -12.80 |
| 2026-05 | 1566 | 406 | 27c | -8.14 | -14.72 to -1.55 | -3.40 / -12.87 |
| 2026-06 | 245 | 72 | 26c | +5.01 | -12.57 to +22.59 | +8.07 / +1.98 |
| 2026-07 | 889 | 227 | 27c | -5.48 | -14.64 to +3.69 | -11.14 / +0.18 |
| 2026-08 | 2594 | 626 | 27c | -14.97 | -19.94 to -10.01 | -16.11 / -13.83 |
| 2026-09 | 2626 | 678 | 27c | -9.13 | -14.18 to -4.08 | -6.53 / -11.68 |
| 2026-10 | 3122 | 785 | 26c | -8.69 | -13.43 to -3.95 | -8.13 / -9.25 |
| 2026-11 | 683 | 157 | 26c | -16.79 | -26.54 to -7.03 | -28.61 / -5.42 |

## 3. Backward look: what did the draws that came in have in common?

Each cut = draws bought 24 h before at the offer + fee, 15-50c. Cuts found this way are 'found by looking'.

| What | Games | Draw won | Avg price | Per $100 | 90% luck range | 1st half / 2nd half |
|---|---|---|---|---|---|---|
| favourite at 0-55c | 17077 | 4420 | 27c | -9.59 | -11.55 to -7.62 | -8.27 / -10.91 |
| favourite at 55-65c | 780 | 186 | 24c | -5.10 | -15.17 to +4.96 | -6.03 / -4.17 |
| favourite at 65-75c | 376 | 61 | 20c | -20.37 | -35.84 to -4.89 | -20.63 / -20.10 |
| favourite at 75-101c | 99 | 17 | 17c | -0.94 | -37.44 to +35.56 | +7.49 / -9.20 |
| draw price rose 2c+ by kickoff (later info) | 1298 | 351 | 26c | +0.64 | -7.07 to +8.36 | +3.78 / -2.50 |
| draw price fell 2c+ by kickoff (later info) | 5595 | 1366 | 28c | -17.47 | -20.75 to -14.20 | -17.40 / -17.54 |
| Saturday | 6184 | 1577 | 27c | -10.02 | -13.30 to -6.74 | -11.17 / -8.87 |
| Sunday | 5384 | 1364 | 27c | -11.33 | -14.81 to -7.85 | -9.07 / -13.58 |
| weekday (Mon-Fri) | 6764 | 1743 | 27c | -7.77 | -10.98 to -4.56 | -4.80 / -10.74 |
| thin game (under 5,000 contracts traded in all) | 2350 | 175 | 28c | -74.67 | -77.76 to -71.59 | -81.62 / -67.75 |
| busy game (50,000+ contracts) | 6811 | 2339 | 26c | +25.60 | +22.04 to +29.15 | +30.99 / +20.21 |
| women's leagues | 426 | 86 | 26c | -24.08 | -36.39 to -11.77 | -34.36 / -13.81 |
| cups (CUP / POKAL / COPA / TACA) | 623 | 144 | 26c | -16.50 | -26.78 to -6.23 | -17.77 / -15.27 |

## 4. The exam

```
{"bets": 18332, "groups": 18332, "per100": -9.57, "verdict": "Losing", "luck_tries": 461}
{"bets": 15633, "groups": 15633, "per100": -9.44, "verdict": "Losing", "luck_tries": 462}
```

Versions looked at: 121 ({'base': 1, 'hours': 2, 'variants': 4, 'price': 4, 'league': 3, 'league1': 94, 'backward': 13}).

## 5. Biggest single results (24 h rule)

- KXCLUBWCGAME-25JUN30MCIHIL bought at 15c, cost $10.49, back $66.00
- KXLALIGAGAME-25AUG23ATMELC bought at 15c, cost $10.49, back $66.00
- KXLIGUE1GAME-25OCT29FCLPSG bought at 15c, cost $10.49, back $66.00
- KXFIFAGAME-25NOV18BRATUN bought at 15c, cost $10.49, back $66.00
- KXUCLGAME-25DEC10BVBBOG bought at 15c, cost $10.49, back $66.00
