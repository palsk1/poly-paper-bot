"""Completed UTC days only. One state file, independent of all trading processes."""
import csv
import datetime as dt
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import paper
from cards import STATE, dates_due, VERSION


def score(day):
    key = day.replace("-", "")
    folder = paper.root / "days"
    payload = json.loads((folder / (key + ".json")).read_text())
    outcomes = json.loads((folder / (key + "-labels.json")).read_text())
    rows = payload["rows"]
    if not rows or any(dt.datetime.fromtimestamp(r["end"]-180, dt.timezone.utc).date().isoformat() != day
                       for r in rows):
        raise ValueError("Empty or misdated daily input")
    usable = sum(paper.probs(r) is not None for r in rows)
    listed = set(json.loads((folder / (key + "-eligible.json")).read_text()))
    expected = len(listed | {r["id"] for r in rows})
    if not usable or not listed:
        raise ValueError("No current two-sided books")
    results = paper.run(rows, outcomes, key)
    with (paper.root / (key + "-ledger.csv")).open() as fp:
        trades = list(csv.DictReader(fp))
    out = {"usable": usable, "expected": expected,
           "sha256": hashlib.sha256((folder / (key + ".json.gz")).read_bytes()).hexdigest()}
    for model in ("ML", "gaussian"):
        cases = [s for s in results if s["model"] == model and s["qty"] == 10]
        base = next(s for s in cases if s["delay"] == 2 and not s["at_limit"])
        fills = [t for t in trades if t["model"] == model]
        if len(fills) != base["settled"] or abs(sum(float(t["net"]) for t in fills)-base["net"]) > .00001:
            raise ValueError("Unreconciled paper fills")
        out[model] = dict(signals=base["signals"], pending=base["pending"],
                          cases={("limit" if s["at_limit"] else str(s["delay"])): round(s["net"], 5) for s in cases},
                          pending_any=any(s["pending"] for s in cases), fills=fills)
    return out


def refresh(today, state=STATE, limit=2):
    db = json.loads(state.read_text()) if state.exists() else {"version": VERSION, "days": {}}
    if db["version"] != VERSION:
        raise ValueError("Paper version mismatch")
    due = dates_due(today)
    days = db["days"]
    if today > dt.date(2027, 1, 26):
        return
    missing = [d for d in reversed(due) if d not in days]
    retry = [d for d in due if d in days and any(days[d][m]["pending_any"] for m in ("ML", "gaussian"))]
    # Check yesterday's previous upload again once, in case the recorder finished late.
    recent = due[-2:-1] if len(due) >= 2 else []
    if today > dt.date(2027, 1, 21):
        recent = []
    thin = [d for d in due if d in days and days[d]["usable"] < .9*days[d].get("expected",190)]
    # Rotate repairs so that one irrecoverable gap cannot block subsequent days.
    repair = list(dict.fromkeys(missing[1:] + retry + thin + recent))
    if repair:
        i = today.toordinal() % len(repair)
        repair = repair[i:] + repair[:i]
    for day in (missing[:1] + repair)[:limit]:
        try:
            subprocess.run([sys.executable, str(paper.root/"getday.py"), day.replace("-", "")],
                           check=True, timeout=105)
            result = score(day)
            if day in days and result["usable"] < days[day]["usable"]:
                raise ValueError("Refusing to replace a fuller recording")
            days[day] = result
            tmp = state.with_suffix(".tmp")
            tmp.write_text(json.dumps(db, sort_keys=True, indent=1) + "\n")
            tmp.replace(state)
        except Exception as exc:
            print(f"::warning::BTC/ETH paper {day} skipped ({exc})")


if __name__ == "__main__":
    refresh(dt.datetime.now(dt.timezone.utc).date())
