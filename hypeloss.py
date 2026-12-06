"""One-off look at one Kalshi 15-minute market (thread "Review the HYPE bid loss", 6 Dec). Deleted after use."""
import datetime as dt
import json
import sys
import traceback

T = "KXHYPE15M-26DEC061230-30"
EV = "KXHYPE15M-26DEC061230"
UTC = dt.timezone.utc


def main():
    import kcrypto as kc
    import kdocs
    import kfast
    try:
        m = kc.get(f"/markets/{T}").get("market") or {}
        print("MARKET", json.dumps({k: m.get(k) for k in ("ticker", "status", "result", "open_time", "close_time",
              "floor_strike", "expiration_value", "volume", "volume_fp", "settlement_ts", "rules_primary")}))
    except Exception:
        traceback.print_exc()
    for path in ("/markets/trades", "/historical/trades"):
        try:
            rows, cur = [], None
            for _ in range(60):
                p = {"ticker": T, "limit": 1000}
                if cur:
                    p["cursor"] = cur
                res = kc.get(path, p)
                got = res.get("trades") or []
                rows += got
                cur = res.get("cursor")
                if not cur or not got:
                    break
            print("TRADES", path, len(rows))
            if rows:
                print("RAW0", json.dumps(rows[0]))
            out = sorted(r for r in (kfast.tape_row(x) for x in rows) if r)
            for r in out:
                print("T", dt.datetime.fromtimestamp(r[0], UTC).strftime("%H:%M:%S.%f")[:-3], r[1], "yes" if r[2] else "no", r[3])
            if rows:
                break
        except Exception:
            traceback.print_exc()
    try:
        ts = kdocs.series_of(EV)
        print("IDX points", len(ts))
        for p in ts:
            print("I", dt.datetime.fromtimestamp(int(p["t"]) / 1000, UTC).strftime("%H:%M:%S"), p.get("v"))
    except Exception:
        traceback.print_exc()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
    sys.exit(0)
