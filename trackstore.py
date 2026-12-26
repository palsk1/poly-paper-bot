"""Where the finished paper bets live (26 Dec 2026, Jan: "Do it"). GitHub refuses files over 100 MB and
state/tracks.json was at 60 MB, almost all of it old finished bets.

So old finished bets move into state/archive/0001.json, 0002.json ... and tracks.json keeps the newest ones.
Nothing is thrown away and no number changes: load() puts every track's full "closed" list back together, in the
same order, and bot.load("tracks.json") / bot.load_tracks() go through it.

NEVER read state/tracks.json with plain json.load for finished bets: that gives only the last days. Use
bot.load_tracks() or trackstore.load(<state folder>).

In tracks.json each track has "archived": {"0001": how many of its bets are in that file, ...}. The archive always
holds the oldest part of the list. If a count doesn't match, load() stops with an error instead of losing bets.

  python3 trackstore.py selftest
"""
import datetime as dt
import json
import os
import sys

KEEP_DAYS = 3            # finished bets younger than this stay in tracks.json
MIN_BYTES = 5_000_000    # move bets only when at least this much is old enough (about every third day)
FILE_BYTES = 15_000_000  # biggest archive file


def _text(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def _write(path, text):
    with open(path + ".tmp", "w") as fh:
        fh.write(text + "\n")
    os.replace(path + ".tmp", path)


def _path(state, batch):
    return os.path.join(state, "archive", f"{batch}.json")


def load(state, default=None):
    p = os.path.join(state, "tracks.json")
    if not os.path.exists(p):
        return default
    with open(p) as fh:
        tracks = json.load(fh)
    names = sorted({b for tr in tracks.values() for b in tr.get("archived") or {}})
    old = {}
    for b in names:
        with open(_path(state, b)) as fh:
            data = json.load(fh)
        for name, tr in tracks.items():
            n = (tr.get("archived") or {}).get(b)
            if n is None:
                continue
            rows = data.get(name, [])
            if len(rows) != n:
                raise RuntimeError(f"archive {b}: {name} has {len(rows)} finished bets, tracks.json says {n}")
            old.setdefault(name, []).extend(rows)
    for name, rows in old.items():
        tracks[name]["closed"] = rows + tracks[name]["closed"]
    return tracks


def save(state, tracks, now=None):
    """Write tracks.json with the newest finished bets and the rest in the archive. Leaves `tracks` whole; only its
    "archived" counts are updated."""
    os.makedirs(os.path.join(state, "archive"), exist_ok=True)
    cut = ((now or dt.datetime.now(dt.timezone.utc)) - dt.timedelta(days=KEEP_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    batches, start, last = {}, {}, 0
    for name, tr in tracks.items():
        arch = tr.get("archived") or {}
        last = max([last] + [int(b) for b in arch])
        if sum(arch.values()) > len(tr.get("closed") or []):   # bets were taken out: file this track again from scratch
            arch = {}
            tr.pop("archived", None)
        i = 0
        for b in sorted(arch):
            batches.setdefault(b, {})[name] = tr["closed"][i:i + arch[b]]
            i += arch[b]
        start[name] = i

    # old enough and not archived yet: the unbroken oldest part of each list
    ready, size = [], 0
    for name in sorted(tracks):
        rows = tracks[name].get("closed") or []
        i = start[name]
        while i < len(rows) and (rows[i].get("closed_at") or "") < cut:
            n = len(_text(rows[i])) + 1
            ready.append((name, rows[i], n))
            size += n
            i += 1
    if size >= MIN_BYTES:
        used = FILE_BYTES
        for name, row, n in ready:
            if used + n > FILE_BYTES:
                last, used = last + 1, 0
                b = f"{last:04d}"
                batches[b] = {}
            batches[b].setdefault(name, []).append(row)
            used += n
            arch = tracks[name].setdefault("archived", {})
            arch[b] = arch.get(b, 0) + 1
            start[name] += 1

    for b, data in batches.items():     # a file is rewritten only if one of its bets was corrected afterwards
        text = _text(data)
        p = _path(state, b)
        if os.path.exists(p):
            with open(p) as fh:
                if fh.read() == text + "\n":
                    continue
        _write(p, text)
    slim = {name: ({**tr, "closed": tr["closed"][start[name]:]} if start[name] else tr) for name, tr in tracks.items()}
    _write(os.path.join(state, "tracks.json"), _text(slim))


def selftest():
    import copy
    import tempfile
    global MIN_BYTES, FILE_BYTES
    keep = MIN_BYTES, FILE_BYTES
    MIN_BYTES, FILE_BYTES = 200, 900
    try:
        now = dt.datetime(2026, 12, 26, tzinfo=dt.timezone.utc)
        row = lambda d, i: {"closed_at": f"2026-12-{d:02d}T00:00:00Z", "id": i, "pnl": i / 10}
        t = {"a": {"cash": 1.0, "closed": [row(1 + i // 3, i) for i in range(75)]},
             "b": {"cash": 2.0, "closed": [row(10 + i, i) for i in range(16)]}, "c": {"closed": []}}
        plain = lambda x: {n: {k: v for k, v in tr.items() if k != "archived"} for n, tr in x.items()}
        with tempfile.TemporaryDirectory() as d:
            for day in range(4):
                want = copy.deepcopy(plain(t))
                save(d, t, now + dt.timedelta(days=day))
                assert plain(t) == want, "save changed the bets in memory"
                t = load(d)
                assert plain(t) == want, f"round trip {day}"
                t["a"]["closed"].append(row(26 + day, 100 + day))
                t["b"]["closed"][0]["pnl"] = day      # a correction to an archived bet must stick
            raw = json.load(open(os.path.join(d, "tracks.json")))
            assert len(raw["a"]["closed"]) < 20 and len(os.listdir(os.path.join(d, "archive"))) > 2
            t["a"]["closed"] = t["a"]["closed"][60:]  # bets taken out of the score
            want = copy.deepcopy(plain(t))
            save(d, t, now)
            assert plain(load(d)) == want, "after removing bets"
            b = sorted(json.load(open(os.path.join(d, "tracks.json")))["b"]["archived"])[0]
            bad = json.load(open(_path(d, b)))
            bad["b"].pop()
            _write(_path(d, b), _text(bad))
            try:
                load(d)
            except RuntimeError:
                pass
            else:
                raise AssertionError("a damaged archive must stop the bot")
    finally:
        MIN_BYTES, FILE_BYTES = keep
    print("trackstore selftest ok")


if __name__ == "__main__" and sys.argv[1:] == ["selftest"]:
    selftest()
