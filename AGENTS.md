# AGENTS.md (read by Codex and other coding agents)

Start with `HANDOVER.md` (the short map), then `CLAUDE.md` (full rules and "Running right now"), `LEARNINGS.md`
(what we've learned) and `TOOLS.md` (the toolbox: reuse before you build).

Hard rules, short version (details in `HANDOVER.md` part 3 and `CLAUDE.md` "Hard rules"):

1. Paper money only. Never place a real trade. Never ask for, hold or handle any key, login or wallet secret.
2. This repo is public: never write the ntfy topic, tokens, the server IP or real-bot wallet addresses into it.
3. Don't change trading rules of Jan's tracks, lab tracks (frozen to 1 Jan 2027) or locked tests without Jan's OK.
   Bug fixes are fine; always report them.
4. Build no new track unless Jan says "go" for that one. Don't redo dropped ideas.
5. Work on a branch, open a PR, merge only after Jan writes "merge it".
6. Every finished dig updates `LEARNINGS.md` in the same PR; every new or changed tool gets a line in `TOOLS.md`;
   every new track gets a `plain_words.json` entry.
7. Write for Jan in plain everyday words, short sentences, no percentages, say what each number means.

Checks before pushing:

```
python3 -c "import ast;ast.parse(open('bot.py').read())"
python3 bot.py selftest
```

The GitHub Actions bots commit `state/` to `main` every few minutes (`watch:`, `daily:`, `kfxfast:`, `kfastlive:`).
Pull often and never force-push `main`.
