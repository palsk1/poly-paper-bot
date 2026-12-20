# Handover: poly-paper-bot (written 20 Dec 2026, for Codex or any new agent)

Written by Claude for Jan, who is letting another agent (Codex) take a turn at this project.
It is the short map. The long details live in the repo files listed in part 2. Nothing in this file is a secret,
and no secret value is written anywhere in it.

---

## Part 0. For Jan: GitHub keys and logins, step by step

Short answer: **you don't hand over any key.** Codex gets its own login to GitHub, and every key that exists today
stays exactly where it is.

1. **Connect Codex to GitHub with its own app.** In ChatGPT, open Codex, connect GitHub, and install OpenAI's GitHub
   app on your account. When GitHub asks which repos, pick **"Only select repositories"** and choose
   `poly-paper-bot` only. Nothing from Claude's login is shared or needed.
2. **Leave `poly-live-logs` (the private repo) out at first.** It holds the real-money bot code, and the server
   pulls new code from its `main` branch on its own every 10 minutes. A bad merge there reaches real money within
   ~10 minutes. Add it to Codex later only if you want Codex working on the real bots, and then only merge its PRs
   yourself.
3. **The repo secrets stay in GitHub and don't move.** `NTFY_TOPIC` (your phone channel) and `LIVE_LOG_TOKEN`
   (read key for the private repo) sit in poly-paper-bot, Settings, Secrets and variables, Actions. The GitHub
   Actions bots keep using them. Codex never needs to see them. Don't paste them into Codex.
4. **The server keys stay on the server.** `~/.live.env` and `~/.kalshi.key` on the AWS box "Ubuntu-1" hold the
   Kalshi and Polymarket keys and the money caps. No agent ever gets these. Not Claude, not Codex. Codex can't log
   in to your AWS boxes, and shouldn't.
5. **cron-job.org stays as it is.** Its GitHub token (Actions only, this repo only) runs until 3 Nov 2027.
6. **Optional, only if Codex needs to start the `probe` workflow or read release files** (that's how all live data
   is read, see part 5): make a new fine-grained GitHub token for `poly-paper-bot` only (Contents + Actions
   read/write, 30-day expiry) and give it to Codex as an environment value. Note: Codex "secrets" are only visible to
   its setup script, not to the agent itself, so the agent needs a plain environment variable. That means the agent
   can read it, so keep it narrow and short-lived. Never give it access to `poly-live-logs`.
7. **Claude's scheduled tasks keep running unless you turn them off** (claude.ai/code, scheduled tasks):
   - "Poly paper review", 08:14 Stockholm: the morning report, can commit to the repo.
   - The morning skip check, about 07:40 Stockholm: writes `skip/proposal.json` on branch `skip-proposals` of
     `poly-live-logs`, which sends your phone the "Morning check" push. If you turn it off, nothing breaks: no
     answer means nothing is skipped.
   Two agents editing the same repo at the same time will step on each other. Pick one owner per job.
8. **The Claude project memory doesn't travel.** Everything Codex needs is in this repo (this file, `CLAUDE.md`,
   `LEARNINGS.md`, `TOOLS.md`, `README.md`). The shared Claude project files (research write-ups) are copies of
   files already in `backtest/`.

---

## Part 1. What this project is

- **Owner:** Jan, Sweden (Europe/Stockholm time). Often writes Swedish.
- **Goal:** find out, with paper money, which bot strategies on **Polymarket** and **Kalshi** really make money.
  Started 3 Nov 2026. Trial runs until **1 Jan 2027**. Then Jan puts **$300-500 of real money** into the one or two
  strategies that pass the **locked 1 Jan checklist** (`LEARNINGS.md`, "The 1 Jan decision checklist"), or the
  answer is "keep your money". Jan's line: "If we can show with 90% confidence that it works, I'm willing to invest."
- **Small bankroll:** judge every idea on a bank of up to about $300. Jan has no thousands to start with.
- **Jan was burned before** by a bot that looked good on paper and lost live. So every real bot runs next to its
  paper twin, and evidence beats raw P&L.
- **"Every dollar counts"** (Jan, 7 Dec): don't wave off small leads of $1-3 a day. The plan is many small streams
  (crypto, currencies and metals, oil, weather).

## Part 2. Where to read (in this order)

| File | What it is |
|---|---|
| `CLAUDE.md` | The full handover and rules. "Running right now" at the top is the live truth of what runs where; keep it current in every PR. Also the hard rules, how to talk to Jan, every track, every finished dig. Long (about 115 KB), but read the top part and "Hard rules" at least. |
| `LEARNINGS.md` | The main "what we've learned" page: goal, candidates and check dates, the locked 1 Jan checklist, calendar, everything tried and dropped, open questions. **Every finished dig updates it in the same PR.** Its "Live numbers" block is rewritten every morning by `learnings.py`; don't edit between the AUTO markers. |
| `TOOLS.md` | The toolbox. **Read it before building any script or dataset** and reuse what's there. Add one plain line when you add or change a tool. |
| `README.md` | Every track explained. |
| `backtest/PROTOCOL.md` | The test rules and locked pass bars. |
| `backtest/ledger.md` | Every idea ever tried (about 405), kept by `exam.py`. |
| `state/summary.md` | Live scoreboard of every paper track. |
| `poly-live-logs/live/README.md` (private repo) | The real bots: rules, caps, phone words, off switches. |

## Part 3. Hard rules (never break)

1. **Paper money only for the agent.** The agent never places a real trade. Real bots exist, but they run only on
   Jan's server with his keys, and only Jan turns them on.
2. **Never ask for, hold or handle** wallet private keys, exchange logins or API keys. Keys live only on Jan's
   server. Never in the repo (it's public), never in chat.
3. **The ntfy topic is a password.** Only in the repo secret `NTFY_TOPIC`. Never in files or commit messages.
   Also keep out of the public repo: the server's IP address, wallet addresses of the real bots, order numbers.
4. **Rule changes:**
   - Bug fixes are allowed; always tell Jan.
   - Don't change how these trade without Jan's OK: `mirror`, `favorites`, `mirror_unlimited`, `screener`, `arb`,
     `endgame`, `every_horse`, `leader` settings, and every real-money bot.
   - **Lab tracks** (`"lab": true` in config) are frozen until 1 Jan 2027: bug fixes only.
   - Locked tests (PROTOCOL.md) can't be changed. Changing a frozen rule resets its evidence.
   - `claude` (the sandbox track, $50 paper) and `panic_fade` were Claude's own tracks; every change logged in
     `backtest/claude_changes.md`. A new agent should ask Jan before taking them over.
5. **Research mode** (Jan, 10 Nov): keep researching, but **build no new track unless Jan says "go" for that one**.
   Report ONE best candidate; Jan decides. Don't retest dropped ideas the same way (the list is in `LEARNINGS.md`
   "Tried and dropped", each line says "Don't redo" where it applies).
6. **Merges:** work on a branch and open a PR. Merge your own PR only after Jan writes "merge it" for it.
7. **Every lead sits the shared exam** (`exam.py`, report its verdict, not your own), states its **ceiling** (most per
   average day at best size, money needed, size where it stops growing, a bad day in dollars), and does the
   **backward look** (start from the winners and upsets and ask what they had in common). Anything found by looking
   needs fresh weeks before it's believed.

## Part 4. How to talk to Jan

- **Plain everyday words, short sentences.** He reads on his phone. No jargon ("edge", "fill", "book", "trust
  score"). He likes "P&L" and "worst case per $100".
- **No percentages.** Show "cost $4.85, pays $5.00" instead of a rate.
- Say what each number means for him: good, bad, or too early.
- Light snark and humor are welcome.
- Ask before starting a bigger task instead of guessing.
- Strategy verdicts use the fixed words from `bot.plain_verdict()`: "Looks real", "Promising, needs more bets",
  "Ahead, but could be luck", "Behind, but could be bad luck", "Losing", "Too early to tell".
- Every new paper track needs an entry in `plain_words.json` in the same PR (the dashboard's plain card).
- He hates chasing updates: lead with the answer.

## Part 5. What runs where (20 Dec 2026)

### GitHub Actions (public repo, free) — all paper

- `watch.yml` every 5 min (triggered by **cron-job.org**, Jan's account; GitHub's own cron is a backup) and
  `daily.yml` once a day. They run `bot.py` (~130 paper tracks), write `state/` back to `main` (commits named
  `watch:` / `daily:`), share the concurrency group `bot-state`.
- `kfastlive.yml` (fast Kalshi paper bot, nonstop) and `kfxfast.yml` (15-second loop `kfxfast.py` for the fast
  kc_maker paper cards; commits named `kfxfast:`).
- `pages.yml`: the phone dashboard https://palsk1.github.io/poly-paper-bot/ and Jan's private real-money page
  (written as the README of `poly-live-logs`).
- `recorder.yml` (market recordings), `probe.yml` (manual: the agent's window to live data), `backtest.yml`,
  `selftest.yml` (sends a test push).
- `daily.yml` also runs the listen-only paper cards `btc5_seller` (Bitcoin 5-minute seller), `sport_bid` (pre-game
  sports) and the three Kraken cards.
- **Claude's workspace could not reach Polymarket, Kalshi or ntfy directly**, only GitHub. Live data was read by
  starting the `probe` workflow (`gh api -X POST repos/palsk1/poly-paper-bot/actions/workflows/probe.yml/dispatches
  -f ref=main -f inputs[what]=...`) and reading its log. Codex's sandbox will likely be the same or stricter.
- Big data lives in GitHub **releases**, not git: `price-store` (shared backtest price store, `store.py pull/push`),
  `data-YYYYMMDD` (recordings), `quoter-data` (combo listener logs), `speed-data` (speed box logs).

### Jan's AWS Lightsail boxes (Stockholm). Only Jan can log in.

| Box | What runs | Money |
|---|---|---|
| **Ubuntu-1** | The **real-money bots** (code from private repo `poly-live-logs`, folder `~/poly-live`): `kalshi-live` (crypto) and `kfx-live` (currencies and metals). Stopped bots also installed there: `poly-live` (soccer draws, hit its loss stop 24-25 Nov) and `pspeed-live` (Bitcoin speed bot, dropped 2 Dec). Auto-update every 10 min (`live/autoupdate.py`): tests new code with `live/selftest.py` in a side folder, switches, rolls back if a bot won't run. | **REAL** |
| **combo-check-24plan** | `quoter/quoter.py`: the combo "house" listener. Listens to Polymarket parlay requests and writes down what we'd have quoted. No key, never quotes. Logs hourly to release `quoter-data`, scoreboard `state/quoter.json`. **Call it "running on paper", never "parked".** | paper |
| speed box | `quoter/speedcheck.py`: reads public Bitcoin prices and Polymarket's 5-minute windows. Logs to release `speed-data`. | paper |

The listening boxes update themselves from `quoter/` on `main` (`quoter/autoupdate.py`), so keep `quoter.py
selftest` / `speedcheck.py selftest` honest. `bot.box_watch` pushes Jan's phone if a box stops uploading for 2 h.

### Claude cloud tasks (keep running until Jan turns them off)

- "Poly paper review", 08:14 Stockholm: morning report. Opens with the real bots, then alarms, then the dashboard's
  top 10, then the combo house.
- Morning skip check, about 07:40 Stockholm: probe `nfx_skipcheck` (`skipcheck.py`), proposes coins / pairs /
  metals to skip today; Jan answers `yes` / `no` on the phone.

## Part 6. The real-money bots (Jan's, not the agent's)

All code is in the **private** repo `palsk1/poly-live-logs` since 11 Dec. The `live/` folder in this public repo is
an old copy and doesn't run. Paper merges here no longer reach the real bots; a real-bot change is made in the
private repo on purpose, and only with Jan's OK.

- **`kalshi-live` (since 22 Nov):** rule of paper card `kc_maker_safe_usd`. Kalshi 15-minute crypto rounds: a waiting
  bid 1c above the best bid on the likely side, 95c+, 0.75-5.5 minutes left, only when Binance is 2.3+ usual moves
  past the line (2.3 for the real bot, 2.0 for the paper twin). Bet size: phone word wins; with no phone word at
  most $5; the rule itself is a tenth of the account but at most $10 under $200, then 5 cents per $1, never above
  $20. Pauses for the day after 2 lost bids. Stops for good at -$20 total.
- **`kfx-live` (since 11 Dec):** rule of paper card `kc_maker_fxmetal_core`: 5 currency pairs, gold, silver, bid 1c
  above a 95c+ best bid, 1.5-5.5 min left, cushion 2.3 on Kalshi's own number. $5 bids, at most $20 in bids, pause
  after 2 lost bids a day, stop at -$20. Since 16 Dec: no currency-pair bids on rounds closing 21:00-22:30 UTC (the
  New York day change). No rounds on weekends.
- **Phone (Jan's private ntfy channel, the name is only in `~/.live.env`):** `stop`, `stop kalshi`, `stop fx`,
  `start`, `status`, `bet` / `bet kalshi 3` / `bet fx 4` / `bet kalshi auto`, `skip aud gold sol` / `skip` /
  `unskip`, `update`, `updates off` / `updates on`, `help`. `start` never undoes a loss-cap stop.
- Other off switches: `~/live-data/STOP*` files on the server, `live/switch.json` in the private repo (can only
  stop), systemctl.
- Logs: hourly to the private repo's release `live-data` (`kalshi-YYYYMM.jsonl.gz`, `kfx-YYYYMM.jsonl.gz`; lines
  `k` = bid / settled / alive / order_refused). `python3 live/compare.py` = real vs paper.
- **Recent state (20 Dec):** crypto bot: rule unchanged; the first two weeks were lucky (2 losses in ~1,900 bids),
  since 6 Dec 14 losses in ~2,195 with bigger bets. FX bot since 11 Dec: 408 filled, 8 lost, about -$7; the paper
  twin lost too, so it's not a live-only bug. Bids under 97c carry most fx losses (a hunch, 3 losses, found by
  looking).

## Part 7. Dates coming up

| Date | What |
|---|---|
| 21 Dec | **Holdout, scored once:** `mention_no`, soccer draws, `panic_fade_10c`, `boring_no`, `crypto_no`, `combo_moving`, `cs2_fav_day` (PROTOCOL 5). Also first compares of `kc_maker_temp` / `_slow`, `kc_maker_oil` vs `kc_maker_oil_26`, and the combo house verdict (leaning drop unless `combo_legs36` is above +$1 per $100 and 14-21 Dec is ahead). |
| ~23 Dec | First look at `btc5_seller` (Bitcoin 5-minute seller paper card). |
| 26 Dec | Compare `kc_maker_real_no98` (real Kalshi rule without 98-99c bids, PR #314) with the real bot. |
| 1 Jan 2027 | **Money decision** (locked checklist). `arb` pays out. `kalshi_patient` locked test. First looks at the untested tracks. |
| ~4 Jan | First look at `sport_bid`. |
| ~10 Jan | Re-run the Kalshi pick-off check (PR #316). |
| ~1 Mar | First real look at the Kraken cards. |

## Part 8. Open PRs (20 Dec)

poly-paper-bot (mostly research write-ups waiting for Jan's "merge it"): #327 (kc bid cards re-check, 20 Dec),
#326 (forex robot TokyoFix, tiny, no track), #325 (slower checks for real bots, no change), #324 (0DTE options claim,
all lose), #323 (Jon Becker trade dataset, adds nothing), #321 (GPU rental bets), #320 (December seasonality),
#315 (reward programs), #314 (paper card without 98-99c bids), #313 (private page fix), #312 (Kalshi crypto
combos, dropped), #303, #300, #298, #293, #292, and older ones from November (#233, #232, #210, #188, #187, #156,
#61, #60, #58) that are likely stale. Ask Jan which to merge or close; don't merge on your own.

poly-live-logs: #4 (phone alert when a real bot pauses itself).

## Part 9. Open questions for Jan

- Combo house: drop it around 21 Dec, or keep the 3-6 leg card going? (Leaning drop.)
- Morning skip check: drop the "own-currency news means skip all day" part? (Jan's call.)
- Kalshi from Sweden: is it legal for him? (ESMA treats crypto-price questions as binary options for EU retail.) Jan
  checks legal and tax himself.
- When the metals go to real money: remind him copper, platinum and palladium were the weak part (he asked to be
  reminded).
- FX: a 1-minute paper twin was offered (PR #325); no answer yet.

## Part 10. What we've learned, in five lines

1. Only the Kalshi waiting bid on the nearly-sure side in the last minutes (crypto, then currencies and metals) has
   made real money so far, and only a little; one loss eats many wins.
2. Copying wallets, buying favorites, endgame 95-99c buys and most "price is wrong" models lose once you pay real
   prices.
3. Most history "wins" were found by looking at many cuts. They need weeks nobody saw before they're believed.
4. Test at the price people really paid (`exam.fills()`), never at the chart's listed price, and read the biggest
   wins one by one.
5. The full list of about 300 dropped ideas, with "Don't redo" marks, is `LEARNINGS.md` "Tried and dropped".

## Part 11. Working on the code

- `bot.py` is one big file (`watch | daily | summary | selftest | arbtest | dryrun | discover`), every rule is in
  `config.json`. Before pushing: `python3 -c "import ast;ast.parse(open('bot.py').read())"` and `python3 bot.py
  selftest`. Test risky changes offline by mocking `bot.http_json`, or with a `dryrun` probe.
- The bots commit to `main` every few minutes, so rebase or merge often and never force-push `main`.
- Fees: Polymarket = rate x shares x p x (1-p); Kalshi = ceil(0.07 x C x P x (1-P)) to the cent. Kalshi order books
  list bids only.
- Every PR that starts, stops or moves something updates `CLAUDE.md` "Running right now" (and this file's part 5).
