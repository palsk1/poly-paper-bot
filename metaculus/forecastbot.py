"""Forecasting bot for Metaculus' bot tournaments (MiniBench and the FutureEval season). No bets, no money at risk:
it answers questions about the future, and the only cost is the AI bill, which has caps (config.json).

  python3 metaculus/forecastbot.py run        answer open questions in config "tournaments" (only if "live" is true)
  python3 metaculus/forecastbot.py test [n]   answer n (default 2) questions in Metaculus' own test area, for real
  python3 metaculus/forecastbot.py list       show what is open; spends nothing, sends nothing

Needs METACULUS_TOKEN and ANTHROPIC_API_KEY in the environment (repo secrets). The run log is public, so it never
prints a forecast. Tournament rule: nobody may look at an open question's forecast and then adjust the bot."""
import datetime as dt
import json
import os
import pathlib
import subprocess
import sys
import time

import brain
import mcsite
import money

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
LEDGER = ROOT / "state" / "metaculus.json"
DONE = ("sent", "sent_no_comment", "already_answered")


def utcnow():
    return dt.datetime.now(dt.timezone.utc)


def git_save():
    """Pushes the ledger. False when it didn't land: then nothing more may be spent."""
    if os.environ.get("METACULUS_NOSAVE"):
        return True
    cmd = ("git add state/metaculus.json && (git diff --cached --quiet || git commit -q -m "
           "\"metaculus: $(date -u +%Y-%m-%dT%H:%MZ)\") "
           "&& for i in 1 2 3 4; do git pull -q --rebase -X theirs origin main && git push -q origin HEAD:main && exit 0; "
           "git rebase --abort 2>/dev/null; sleep $((i*10)); done; exit 1")
    return subprocess.run(["bash", "-c", cmd], cwd=ROOT).returncode == 0


def pause(ledger, why, save):
    """Something Jan has to fix. Rest 6 hours, so it gives one failed run (one e-mail) and not one every 5 minutes."""
    ledger.d["paused_until"] = (utcnow() + dt.timedelta(hours=6)).isoformat()
    ledger.d["paused_why"] = why
    ledger.save()
    save()
    print(f"::error::{why}. Trying again in 6 hours.")
    return 1


def answered(q):
    latest = (q.get("my_forecasts") or {}).get("latest") or {}
    return latest.get("forecast_values") is not None


def todo(tournaments, ledger, cfg):
    """Open questions not answered yet, the one that closes first on top."""
    out, seen = [], set()
    for t in tournaments:
        for post in mcsite.open_posts(t):
            q = post.get("question")      # groups and either/or posts have no single question: skipped
            if not q or q["id"] in seen or q.get("status") != "open" or q.get("type") not in mcsite.KINDS:
                continue
            seen.add(q["id"])
            old = ledger.get(q["id"])
            if answered(q) or old.get("status") in DONE or old.get("tries", 0) >= cfg["max_tries_per_question"]:
                continue
            out.append((q.get("scheduled_close_time") or "9999", post["id"], q["id"]))
    return sorted(out)


def answer(post_id, qid, mind, ledger, cfg, save=git_save):
    """One question from start to finish. Returns its status word."""
    q = mcsite.post_details(post_id)["question"]      # fresh: also shows whether we answered it already
    if answered(q):
        ledger.d["questions"].setdefault(str(qid), {"post": post_id, "tries": 0, "usd": {}})["status"] = "already_answered"
        ledger.save()
        return "already_answered"
    reserve = cfg["reserve_usd_per_question"]
    day = ledger.start(qid, post_id, reserve)
    ledger.save()
    if not save():
        raise RuntimeError("could not save the ledger, so no money is spent")
    status = "failed"
    try:
        value, text = mind.forecast(q, utcnow().strftime("%Y-%m-%d %H:%M"))
        mcsite.send_forecast(qid, q["type"], value)
        status = "sent_no_comment"
        mcsite.send_comment(post_id, text)
        status = "sent"
    except brain.NoAI:
        ledger.get(qid)["tries"] -= 1     # not the question's fault
        raise
    finally:
        ledger.settle(qid, day, reserve, mind.usd, status)
        ledger.save()
        save()
    return status


def work(tournaments, cfg, limit=None, make_brain=None, save=git_save, ledger_path=LEDGER):
    if make_brain is None:
        make_brain = lambda: brain.Brain(cfg)  # noqa: E731
    ledger = money.Ledger(ledger_path)
    if ledger.d.get("paused_until", "") > utcnow().isoformat():
        print(f"paused until {ledger.d['paused_until'][:16]} UTC: {ledger.d['paused_why']}")
        return 0
    stop_at = time.time() + cfg["minutes_per_run"] * 60
    try:
        jobs = todo(tournaments, ledger, cfg)
    except mcsite.SiteError as e:
        if "HTTP 4" in str(e):
            return pause(ledger, "Metaculus refused the bot's token", save)
        print(f"::warning::Metaculus can't be read right now: {e}")
        return 0
    print(f"{len(jobs)} open question(s) to answer")
    bad = done = 0
    for _, post_id, qid in jobs[:limit]:
        if time.time() > stop_at:
            print("time is up, the rest waits for the next run")
            break
        if not ledger.room(cfg):
            print(f"AI budget reached (today ${ledger.spent(utcnow().strftime('%Y-%m-%d')):.2f}, "
                  f"this month ${ledger.spent(utcnow().strftime('%Y-%m')):.2f}): stopping")
            break
        try:
            status = answer(post_id, qid, make_brain(), ledger, cfg, save)
        except brain.NoAI as e:
            return pause(ledger, str(e), save)
        except Exception as e:            # one bad question must not stop the others
            if "no money is spent" in str(e):
                raise
            status = f"failed: {type(e).__name__}: {str(e)[:300]}"
        ok = status in DONE and status != "sent_no_comment"
        bad += not ok
        done += ok
        usd = sum(ledger.get(qid).get("usd", {}).values())
        print(f"https://www.metaculus.com/questions/{post_id}/ {status} (${usd:.2f})", flush=True)
    print(f"{'::warning::' if bad else ''}done: {done} ok, {bad} with trouble")
    return bad if not done else 0         # a red run (and its e-mail) only when nothing worked


def main(argv):
    cfg = json.loads((HERE / "config.json").read_text())
    cmd = argv[0] if argv else "list"
    need = ["METACULUS_TOKEN"] + ([] if cmd == "list" else ["ANTHROPIC_API_KEY"])
    missing = [k for k in need if not os.environ.get(k)]
    if missing:
        print("not set up yet, missing repo secret(s): " + ", ".join(missing))
        return 0 if cmd == "run" else 1
    if cmd == "list":
        for t in cfg["tournaments"]:
            posts = mcsite.open_posts(t)
            print(f"{t}: {len(posts)} open post(s)")
            for p in posts:
                q = p.get("question") or {}
                print(f"  {q.get('type', 'skipped kind')}: {p.get('title')} (closes {q.get('scheduled_close_time')})")
        return 0
    if cmd == "test":
        return 1 if work([cfg["test_tournament"]], cfg, limit=int(argv[1]) if len(argv) > 1 else 2) else 0
    if cmd == "run":
        if not cfg["live"]:
            print('"live" is false in metaculus/config.json: nothing done')
            return 0
        return 1 if work(cfg["tournaments"], cfg) else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
