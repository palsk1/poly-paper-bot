"""The AI bill: what each answer cost, and the caps. The ledger (state/metaculus.json) is public, so it holds only
question ids, costs and a status word. Never a forecast, never a key."""
import datetime as dt
import json
import pathlib

# dollars per million tokens: input, 5-minute cache write, cache read, output (platform.claude.com pricing, 25 Dec 2026)
PRICES = {
    "claude-opus-5-6": (4.0, 5.0, 0.20, 20.0),
    "claude-sonnet-5-6": (2.0, 2.5, 0.10, 10.0),
}
UNKNOWN = (10.0, 12.5, 1.0, 50.0)         # a model not listed (such as a stand-in after a refusal): count it as dear
SEARCH_USD = 0.01


def cost(model, usage):
    p_in, p_write, p_read, p_out = PRICES.get(model, UNKNOWN)
    tools = getattr(usage, "server_tool_use", None)
    return ((usage.input_tokens or 0) * p_in
            + (getattr(usage, "cache_creation_input_tokens", 0) or 0) * p_write
            + (getattr(usage, "cache_read_input_tokens", 0) or 0) * p_read
            + (usage.output_tokens or 0) * p_out) / 1e6 \
        + (getattr(tools, "web_search_requests", 0) or 0) * SEARCH_USD


class Ledger:
    def __init__(self, path):
        self.path = pathlib.Path(path)
        self.d = json.loads(self.path.read_text()) if self.path.exists() else {"questions": {}}

    def save(self):
        self.path.write_text(json.dumps(self.d, indent=1, sort_keys=True) + "\n")

    def get(self, qid):
        return self.d["questions"].get(str(qid), {})

    def spent(self, prefix):
        """Dollars on days starting with prefix ('2026-12' or '2026-12-25'), UTC."""
        return sum(usd for q in self.d["questions"].values() for day, usd in q["usd"].items() if day.startswith(prefix))

    def room(self, cfg, now=None):
        """True when one more question's reserve fits under both caps."""
        now = now or dt.datetime.now(dt.timezone.utc)
        need = cfg["reserve_usd_per_question"]
        return (self.spent(now.strftime("%Y-%m-%d")) + need <= cfg["max_usd_per_day"] + 1e-9
                and self.spent(now.strftime("%Y-%m")) + need <= cfg["max_usd_per_month"] + 1e-9)

    def start(self, qid, post, reserve, now=None):
        """Books the reserve BEFORE any money is spent; settle() swaps it for the real cost. A run that dies halfway
        leaves the reserve in place, so the caps can only err on the careful side."""
        day = (now or dt.datetime.now(dt.timezone.utc)).strftime("%Y-%m-%d")
        q = self.d["questions"].setdefault(str(qid), {"post": post, "tries": 0, "usd": {}})
        q["tries"] += 1
        q["status"] = "started"
        q["usd"][day] = round(q["usd"].get(day, 0) + reserve, 4)
        return day

    def settle(self, qid, day, reserve, real, status):
        q = self.d["questions"][str(qid)]
        q["usd"][day] = round(max(0.0, q["usd"][day] - reserve + real), 4)
        q["status"] = status
