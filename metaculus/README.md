# Forecasting bot (Metaculus)

An automatic bot that answers questions about the future in Metaculus' bot tournaments, where the best bots share
prizes. No bets and no Kalshi / Polymarket. The only money at risk is the AI bill.

**Status (25 Dec 2026): built, tested offline only, switched off.** It has never spoken to the real site or the real AI.

## How it works

1. Looks for open questions in MiniBench (about 60 questions every two weeks, $1,000 a round) and, from 25 Jan 2027, the
   spring season (project 33232).
2. Claude searches the web (about 5 searches) and writes notes with sources.
3. Three separate forecasts on the same notes, each from another starting point. The middle one is sent.
4. The reasoning is posted as a private comment, which the rules ask for.
5. The cost goes into `state/metaculus.json`. Question ids and dollars only, because this repo is public.

It never sees other people's forecasts (the site's crowd number is not shown to the AI, and metaculus.com is blocked in the
search). It skips date questions and question groups for now.

## What it costs

Rough guess, not measured: about 50 cents a question with Claude Opus 5.6, half of that with Sonnet 5.6. The test run
measures it. Caps in `config.json`: $3 a day, $10 a month. A dollar is booked before each question and swapped for the real
cost afterwards, so a crash can't slip past the caps. If the booking can't be saved, nothing is spent. The cap is the bot's
own; the outer wall is the credit on the Anthropic account with auto-reload off.

## Jan's steps, once

1. Make an account and a bot: <https://www.metaculus.com/futureeval/participate/>. One bot per person.
2. Fill in the season's form (three questions): <https://forms.gle/aQdYMq9Pisrf1v7d8>. Needed for prizes, every season.
3. Get an API key at <https://platform.claude.com/settings/keys>. A Claude Max plan includes $100 of API credit a month: claim it
   on claude.ai under Settings > Billing. Without it: buy credit (at least $5). Leave auto-reload off.
4. Add two repo secrets (Settings > Secrets and variables > Actions): `METACULUS_TOKEN` and `ANTHROPIC_API_KEY`. Never in chat.

Then: run the workflow `metaculus` with `list`, then `test`. If the test looks right, go live as described at the top of
`.github/workflows/metaculus.yml`.

## Rules to keep

- Nobody looks at the bot's answer to an open question and then changes the bot or the answer. Bug fixes are fine.
- One bot per person. Every forecast needs its comment.

Self-test: `pip install -r metaculus/requirements.txt && python3 metaculus/selftest.py` (no key, no cost).
Calls to the site follow Metaculus' own template (github.com/Metaculus/metac-bot-template).
