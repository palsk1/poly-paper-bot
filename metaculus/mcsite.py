"""Metaculus' web API, the few calls the bot needs. The token comes from the environment and is never printed."""
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://www.metaculus.com/api"
KINDS = ["binary", "multiple_choice", "numeric", "discrete"]


class SiteError(RuntimeError):
    pass


def call(path, body=None, tries=3):
    req = urllib.request.Request(
        BASE + path, data=None if body is None else json.dumps(body).encode(),
        headers={"Authorization": f"Token {os.environ['METACULUS_TOKEN']}", "Content-Type": "application/json",
                 "Accept": "application/json", "User-Agent": "forecast-bot/1.0"})
    for i in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                raw = r.read()
                return json.loads(raw) if raw else None
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500:
                raise SiteError(f"{path.split('?')[0]}: HTTP {e.code} {e.read()[:300].decode('utf-8', 'replace')}") from None
            err = f"HTTP {e.code}"
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            err = repr(e)
        if i < tries - 1:
            time.sleep(5 * (i + 1))
    raise SiteError(f"{path.split('?')[0]}: {err} after {tries} tries")


def open_posts(tournament):
    out, offset = [], 0
    while True:
        q = urllib.parse.urlencode({"limit": 50, "offset": offset, "tournaments": tournament, "statuses": "open",
                                    "forecast_type": ",".join(KINDS), "include_description": "true"})
        page = call(f"/posts/?{q}")
        out += page["results"]
        if not page.get("next") or not page["results"]:
            return out
        offset += 50


def post_details(post_id):
    return call(f"/posts/{post_id}/")


def send_forecast(question_id, kind, value):
    body = {"question": question_id, "source": "api", "probability_yes": None,
            "probability_yes_per_category": None, "continuous_cdf": None}
    body[{"binary": "probability_yes", "multiple_choice": "probability_yes_per_category"}.get(kind, "continuous_cdf")] = value
    call("/questions/forecast/", [body])


def send_comment(post_id, text):
    # one try only: a comment that arrived but answered late would otherwise be posted twice
    call("/comments/create/", {"text": text, "parent": None, "included_forecast": True, "is_private": True,
                               "on_post": post_id}, tries=1)
