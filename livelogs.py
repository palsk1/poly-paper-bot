"""Read the real bots' notebooks (release `live-data`) from wherever they are.

Since 3 Dec (Jan: "move only real bits") the bots upload to the PRIVATE repo palsk1/poly-live-logs once Jan has
pasted its key on the server. Readers (dashboard, live/compare.py, bigbets.py) look there first when the key
LIVE_LOG_TOKEN is in their environment (repo secret of the same name for GitHub jobs), and fall back to the old
public release in this repo, so they keep working before, during and after the move.

    import livelogs
    raw = livelogs.fetch("kalshi-202612.jsonl")   # unzipped bytes, None if the file is in neither place

fetch() raises on network trouble (so callers can retry), and returns None only for "not there".
"""
import gzip
import json
import os
import urllib.error
import urllib.request

PUBLIC = "palsk1/poly-paper-bot"
PRIVATE = os.environ.get("LIVE_LOG_REPO") or "palsk1/poly-live-logs"
TAG = "live-data"
UA = "poly-paper-bot live logs"
_assets = {}          # repo -> {asset name: id}, read once per run


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None   # GitHub sends private files from a signed address that refuses our key: follow it by hand


def _api(url, token, accept="application/vnd.github+json"):
    h = {"User-Agent": UA, "Accept": accept, "X-GitHub-Api-Version": "2022-11-28"}
    if token:
        h["Authorization"] = f"Bearer {token}"
    return urllib.request.Request(url, headers=h)


def private_names(token):
    """{file name: asset id} of the private release, {} when it isn't there (yet)."""
    if PRIVATE not in _assets:
        try:
            with urllib.request.urlopen(_api(f"https://api.github.com/repos/{PRIVATE}/releases/tags/{TAG}", token),
                                        timeout=30) as r:
                rel = json.load(r)
        except urllib.error.HTTPError as e:
            if e.code not in (401, 403, 404):
                raise
            # 404: not made yet (or the key can't see the repo); 401/403: wrong or expired key. Say so loudly and use
            # the public release, so a key problem empties nothing that is still public.
            print(f"livelogs: private release in {PRIVATE} not readable (HTTP {e.code}), using the public one")
            rel = {}
        names, page = {}, 1
        while rel.get("id"):
            with urllib.request.urlopen(_api(f"https://api.github.com/repos/{PRIVATE}/releases/{rel['id']}/assets"
                                             f"?per_page=100&page={page}", token), timeout=30) as r:
                got = json.load(r)
            names.update({a["name"]: a["id"] for a in got})
            if len(got) < 100:
                break
            page += 1
        _assets[PRIVATE] = names
    return _assets[PRIVATE]


def _private(name, token):
    aid = private_names(token).get(name)
    if aid is None:
        return None
    opener = urllib.request.build_opener(_NoRedirect)
    try:
        with opener.open(_api(f"https://api.github.com/repos/{PRIVATE}/releases/assets/{aid}", token,
                              "application/octet-stream"), timeout=60) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        if e.code not in (301, 302, 303, 307, 308):
            raise
        loc = e.headers.get("Location")
    with urllib.request.urlopen(urllib.request.Request(loc, headers={"User-Agent": UA}), timeout=60) as r:
        return r.read()


def _public(name):
    url = f"https://github.com/{PUBLIC}/releases/download/{TAG}/{name}"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def fetch(name):
    """One notebook file by its plain name ("kalshi-state.json", "poly-202611.jsonl"), unzipped."""
    gz = name + ".gz"
    token = os.environ.get("LIVE_LOG_TOKEN")
    raw = _private(gz, token) if token else None
    if raw is None:
        raw = _public(gz)
    return gzip.decompress(raw) if raw is not None else None


def where():
    token = os.environ.get("LIVE_LOG_TOKEN")
    if token and private_names(token):
        return f"private repo {PRIVATE}"
    return "public release (old place)"


if __name__ == "__main__":
    print("reading from:", where())
    for n in ("kalshi-state.json", "poly-state.json", "pspeed-state.json", "kfx-state.json"):
        b = fetch(n)
        print(n, "missing" if b is None else f"{len(b)} bytes")
