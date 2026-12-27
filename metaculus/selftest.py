"""Offline check of the forecasting bot: made-up questions, a made-up site and a made-up AI. No key, no cost.
Run: python3 metaculus/selftest.py   (needs: pip install -r metaculus/requirements.txt)"""
import contextlib
import datetime as dt
import io
import json
import os
import pathlib
import random
import sys
import tempfile
from types import SimpleNamespace as NS

import brain
import forecastbot
import mcsite
import money
import shapes

CFG = json.loads((pathlib.Path(__file__).parent / "config.json").read_text())
fails = checks = 0


def ok(what, cond):
    global fails, checks
    checks += 1
    if not cond:
        fails += 1
        print("FAIL", what, file=sys.stderr)


def raises(what, f, *a):
    try:
        f(*a)
    except (ValueError, KeyError, RuntimeError):
        return ok(what, True)
    ok(what, False)


def question(qid, kind, **kw):
    base = {"id": qid, "type": kind, "title": f"Question {qid}", "description": "b", "resolution_criteria": "r", "fine_print": "",
            "status": "open", "scheduled_close_time": f"2027-01-0{qid}", "scaling": {}, "open_lower_bound": False,
            "open_upper_bound": False, "unit": "$"}
    return {**base, **kw}


QS = {
    1: question(1, "binary"),
    2: question(2, "multiple_choice", options=["Red", "Blue, dark", "Other"]),
    3: question(3, "numeric", scaling={"range_min": 0, "range_max": 1000, "zero_point": None}, open_upper_bound=True),
    4: question(4, "numeric", scaling={"range_min": 1, "range_max": 10000, "zero_point": 0}, open_lower_bound=True, open_upper_bound=True),
    5: question(5, "discrete", scaling={"range_min": -0.5, "range_max": 10.5, "zero_point": None, "inbound_outcome_count": 11}, open_upper_bound=True),
}


class FakeStream:
    def __init__(self, r):
        self.r = r

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def get_final_message(self):
        return self.r


class FakeAI:
    """Answers like the real thing: one paused research turn, notes, then answers that fit the asked-for format."""

    def __init__(self, broken=0):
        self.calls, self.broken = [], broken
        self.beta = NS(messages=self)

    def stream(self, **kw):
        self.calls.append(kw)
        use = NS(input_tokens=5000, cache_creation_input_tokens=1000, cache_read_input_tokens=0, output_tokens=2000,
                 server_tool_use=NS(web_search_requests=3) if "tools" in kw else None)
        if "tools" in kw:
            paused = len(kw["messages"]) == 1
            return FakeStream(NS(model=kw["model"], usage=use, stop_reason="pause_turn" if paused else "end_turn",
                                 container=NS(id="c1"), content=[NS(type="text", text="notes " * 60)]))
        props = kw["output_config"]["format"]["schema"]["properties"]
        ask = kw["messages"][0]["content"][0]["text"]
        a = {"reasoning": "because"}
        if self.broken:
            self.broken -= 1
            return FakeStream(NS(model=kw["model"], usage=use, stop_reason="max_tokens", container=None, content=[]))
        if "chance_of_yes" in props:
            a["chance_of_yes"] = random.choice([0.2, 0.3, 0.4])
        elif "chances" in props:
            names = [x[2:] for x in ask.split("exactly:\n")[1].split("\n") if x.startswith("- ")]
            a["chances"] = [{"option": n, "chance": 1 / len(names)} for n in names]
        else:
            a.update({f"p{p}": 10 + 5 * p for p in shapes.PERCENTILES})
        return FakeStream(NS(model=kw["model"], usage=use, stop_reason="end_turn", container=None,
                             content=[NS(type="thinking", thinking=""), NS(type="text", text=json.dumps(a))]))


def test_shapes():
    ok("binary middle", shapes.binary([0.2, 0.9, 0.4]) == 0.4)
    ok("binary never 0", shapes.binary([0.0]) == 0.01)
    raises("binary in 100s refused", shapes.binary, [35])
    s = shapes.shares([{"a": 1, "b": 0}, {"a": 1, "b": 0}], ["a", "b"])
    ok("shares add up, none at 0", abs(sum(s.values()) - 1) < 1e-9 and s["b"] >= 0.0099)
    raises("wrong option refused", shapes.shares, [{"a": 1, "c": 0}], ["a", "b"])
    rnd = random.Random(1)
    for i in range(3000):
        lo, hi = 0.0, 10 ** rnd.uniform(-1, 6)
        zero = rnd.choice([None, None, -hi * 0.01, -hi])
        mid, wide = rnd.uniform(-0.3, 1.3) * hi, hi * 10 ** rnd.uniform(-6, 0.3)
        vals = sorted(rnd.gauss(mid, wide) for _ in shapes.PERCENTILES)
        if rnd.random() < 0.2:
            vals = [vals[4]] * 9          # all the same number
        ol, oh, size = rnd.random() < 0.5, rnd.random() < 0.5, rnd.choice([201, 201, 201, 6, 31, 101])
        try:
            shapes.cdf_from_percentiles(dict(zip(shapes.PERCENTILES, vals)), lo, hi, zero, ol, oh, size)
        except ValueError as e:
            if "far outside" not in str(e):
                ok(f"random cdf {i}: {e}", False)
        n = rnd.randint(2, 60)
        probs = [rnd.random() ** 6 for _ in range(n)]
        shapes.cdf_from_outcomes(rnd.random() * ol, probs, rnd.random() * oh, ol, oh)
    ok("3,000 random number answers all legal", True)
    pct = {1: 100, 5: 200, 10: 250, 25: 400, 50: 500, 75: 600, 90: 750, 95: 800, 99: 900}
    c = shapes.cdf_from_percentiles(pct, 0, 1000, None, False, False)
    ok("middle lands in the middle", abs(c[100] - 0.5) < 0.01 and abs(c[50] - 0.1) < 0.01)
    c = shapes.cdf_from_percentiles({p: 10 ** (p / 25) for p in shapes.PERCENTILES}, 1, 10000, 0, False, False)
    ok("stretched (log) scale", abs(c[100] - 0.5) < 0.02)
    c = shapes.cdf_from_outcomes(0, [0, 0, 1, 0], 0, False, False)
    ok("a sure whole number stays sure", c[3] - c[2] > 0.95)
    c = shapes.cdf_from_percentiles({p: 500 + p / 1e6 for p in shapes.PERCENTILES}, 0, 1000, None, True, True)
    ok("a very sure number stays close to itself", c[104] - c[96] > 0.95)
    raises("wrong unit refused", shapes.cdf_from_percentiles, {p: 1e9 + p for p in shapes.PERCENTILES}, 0, 1000, None, True, True)
    raises("numbers going down refused", shapes.merge_percentiles, [{p: -p for p in shapes.PERCENTILES}])


def test_money():
    use = NS(input_tokens=1_000_000, cache_creation_input_tokens=0, cache_read_input_tokens=0, output_tokens=100_000,
             server_tool_use=NS(web_search_requests=5))
    ok("cost", abs(money.cost("claude-opus-5-6", use) - 6.05) < 1e-9)
    ok("unknown model counts as dear", money.cost("x", use) > 6.05)
    ok("our model has a price", CFG["model"] in money.PRICES)
    with tempfile.TemporaryDirectory() as d:
        led = money.Ledger(pathlib.Path(d) / "l.json")
        t = dt.datetime(2026, 12, 31, 23, 0, tzinfo=dt.timezone.utc)
        cfg = {**CFG, "max_usd_per_day": 2.0, "max_usd_per_month": 2.5, "reserve_usd_per_question": 1.0}
        ok("room at the start", led.room(cfg, t))
        led.start(1, 1, 1.0, t)
        led.start(2, 2, 1.0, t)           # a crashed run: the reserve stays booked
        ok("no room after two reserves", not led.room(cfg, t))
        led.settle(1, "2026-12-31", 1.0, 0.3, "sent")
        ok("settled to the real cost", abs(led.spent("2026-12") - 1.3) < 1e-9)
        ok("month cap holds", led.room(cfg, t) is False)
        ok("new month, new room", led.room(cfg, dt.datetime(2027, 1, 1, tzinfo=dt.timezone.utc)))
        led.save()
        ok("ledger survives", money.Ledger(led.path).d == led.d)


def test_flow():
    sent, comments, saves = {}, {}, []
    mcsite.open_posts = lambda t: [{"id": 100 + i, "question": dict(q)} for i, q in QS.items()] + [{"id": 1, "group_of_questions": {}}]
    mcsite.post_details = lambda pid: {"question": {**QS[pid - 100], "aggregations": {"secret": "CROWD-73"},
                                                    "my_forecasts": {"latest": {"forecast_values": [1]}} if pid - 100 in sent else None}}
    mcsite.send_forecast = lambda qid, kind, v: sent.__setitem__(qid, v)
    mcsite.send_comment = lambda pid, text: comments.__setitem__(pid, text)
    ai = FakeAI(broken=1)
    with tempfile.TemporaryDirectory() as d:
        path = pathlib.Path(d) / "l.json"
        cfg = {**CFG, "max_usd_per_day": 50, "max_usd_per_month": 50}
        go = lambda c, save=lambda: saves.append(1) or True: forecastbot.work(["t"], c, make_brain=lambda: brain.Brain(c, ai), save=save, ledger_path=path)  # noqa: E731
        log = io.StringIO()
        with contextlib.redirect_stdout(log):
            raises("no ledger, no spending", go, cfg, lambda: False)
        ok("nothing asked without a ledger", not ai.calls)
        path.unlink()
        with contextlib.redirect_stdout(log):
            bad = go(cfg)
        ok("all five kinds answered" + log.getvalue() * bool(bad), bad == 0 and set(sent) == set(QS))
        ok("comment on each", len(comments) == 5 and all("Research notes" in c for c in comments.values()))
        ok("cdf sizes", len(sent[3]) == 201 and len(sent[4]) == 201 and len(sent[5]) == 12)
        ok("options", set(sent[2]) == {"Red", "Blue, dark", "Other"})
        ok("a cut-off answer was dropped", "Middle of 2" in comments[101] and "Middle of 3" in comments[102])
        ok("crowd forecast never shown to the AI", "CROWD-73" not in str(ai.calls))
        ok("paused search resumed in its container", any(c.get("container") == "c1" for c in ai.calls))
        ok("log holds no forecast or reasoning", "because" not in log.getvalue() and "0.3" not in log.getvalue().replace("$0.3", ""))
        ok("ledger holds no forecast", set(money.Ledger(path).get(3)) == {"post", "tries", "usd", "status"})
        n = len(ai.calls)
        with contextlib.redirect_stdout(log):
            go(cfg)
        ok("second run asks nothing", len(ai.calls) == n)
        path.unlink(); sent.clear()
        with contextlib.redirect_stdout(log):
            go({**cfg, "max_usd_per_day": 1.2})
        ok("day cap stops it after one", len(sent) == 1)
        path.unlink(); sent.clear()
        mcsite.send_forecast = lambda *a: (_ for _ in ()).throw(mcsite.SiteError("no"))
        with contextlib.redirect_stdout(log):
            for _ in range(4):
                go(cfg)
        led = money.Ledger(path)
        ok("gives up after two tries, cost kept", led.get(1)["tries"] == 2 and led.spent("20") > 0.5)


def test_pause():
    mcsite.open_posts = lambda t: [{"id": 101, "question": dict(QS[1])}]
    mcsite.post_details = lambda pid: {"question": dict(QS[1])}

    def broke(*a):
        raise brain.NoAI("no credit")
    with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()):
        path = pathlib.Path(d) / "l.json"
        go = lambda: forecastbot.work(["t"], CFG, make_brain=lambda: NS(forecast=broke, usd=0.0), save=lambda: True, ledger_path=path)  # noqa: E731
        ok("no credit: one red run", go() == 1)
        ok("then quiet", go() == 0)
        led = money.Ledger(path)
        ok("the question keeps its tries, no cost", led.get(1)["tries"] == 0 and led.spent("20") == 0)
        path.unlink()
        mcsite.open_posts = lambda t: (_ for _ in ()).throw(mcsite.SiteError("/posts/: HTTP 401 x"))
        ok("bad token: one red run, then quiet", go() == 1 and go() == 0)


def test_main():
    keep = {k: os.environ.pop(k, None) for k in ("METACULUS_TOKEN", "ANTHROPIC_API_KEY")}
    log = io.StringIO()
    with contextlib.redirect_stdout(log):
        ok("no keys: quiet, no error", forecastbot.main(["run"]) == 0)
    os.environ.update({k: v for k, v in keep.items() if v})


def test_sdk():
    """The real SDK accepts every setting we send (fails before any network use if a name is wrong)."""
    import inspect

    import anthropic
    real = set(inspect.signature(anthropic.Anthropic(api_key="x").beta.messages.stream).parameters)
    ai = FakeAI()
    brain.Brain(CFG, ai).forecast(QS[1], "2027-01-01")
    ok("SDK knows our settings", set().union(*ai.calls) <= real)


for t in (test_shapes, test_money, test_flow, test_pause, test_main, test_sdk):
    t()
print(f"{'ALL OK' if not fails else str(fails) + ' FAILED'} ({checks} checks)")
sys.exit(bool(fails))
