import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from .ledger import SOURCE, UTC, orders, score, select
from .cards import render


def bid(ticker, price=.98, side="yes", tm="18:42:00"):
    return dict(ts=f"2026-12-20T{tm}Z", type="kmaker_order", track=SOURCE, price=price,
                ticker=ticker, side=side, shares=6)


def fill(b, qty=6, win=True):
    return dict(ticker=b["ticker"], close="2026-12-20T18:45:00Z", price=b["price"], side=b["side"],
                closed_at="2026-12-20T18:49:01Z", shares=qty, exit=int(win), entry_fee=0, exit_fee=0,
                pnl=qty*(int(win)-b["price"]), cost=qty*b["price"], tape_complete=True)


class Cards(unittest.TestCase):
    def setUp(self):
        self.events = [bid("Z",.979),bid("Q"),bid("A",.991),bid("N",.95,"no"),
                       bid("M",.98,"no"),bid("Y",.999,"no"),bid("D",.99,tm="18:58:00")]
        self.track = dict(orders={"D":dict(close="2026-12-20T19:00:00Z",price=.99,side="yes")},
                          closed=[fill(self.events[2],win=False),fill(self.events[1],qty=2),fill(self.events[3])],
                          unfilled=3)

    def test_exact_threshold_unfilled_slots_separate_sides_and_rollover(self):
        v = orders(self.events,self.track)
        self.assertEqual([x["key"] for x in select(v,"98")],["Q","A","M","Y","D"])
        self.assertEqual([x["key"] for x in select(v,"two")],["Z","Q","N","M","D"])
        a, b = score(v,"98"),score(v,"two")
        self.assertAlmostEqual(a["net"],.04-5.946)
        self.assertAlmostEqual(b["net"],.04+.30)
        self.assertAlmostEqual(b["locked"],5.94)
        self.assertEqual(a["partial"],1)
        self.assertEqual(len(b["pending"]),1)
        self.assertEqual(len(b["buys"]),2)
        self.assertAlmostEqual(a["dd"],5.906)

    def test_missing_and_duplicate(self):
        self.assertEqual(len(orders(self.events*2,self.track)),7)
        for events in [self.events[1:], self.events+[bid("Z",.98)]]:
            with self.assertRaises(ValueError):
                orders(events,self.track)

    def test_idle_reason_is_separate_from_purchases(self):
        items = {"KXETH15M":dict(ts="2026-12-20T18:43:49Z",side="yes",bid=.991,z_usd=2.01,placed=False),
                 "KXBTC15M":dict(ts="2026-12-20T18:43:48Z",side="no",bid=.74,placed=False)}
        s = render(dict(closed=[],orders={},unfilled=0,last_check=items),None)
        self.assertIn("Move too small after dollar adjustment",s)
        self.assertIn("Below the 95¢ starting price",s)
        self.assertEqual(s.count("Waiting for a first buy"),2)

    def test_rebuild_is_idempotent(self):
        with tempfile.TemporaryDirectory() as folder:
            f = Path(folder)/"events.jsonl"
            f.write_text("\n".join(map(json.dumps,self.events+[dict(self.events[1],track="else")])))
            now = dt.datetime(2026,12,20,19,tzinfo=UTC)
            a = render(self.track,f,now)
            self.assertEqual(a, render(self.track,f,now))
            self.assertIn("Two bids per direction",a)
            self.assertIn("2 buys · 1 pending",a)
            self.assertEqual(a.count('<article class="card"'),2)
            self.assertNotIn("Waiting for a first buy",a)
            self.assertIn("Waiting for a first buy",render(None,None,now))

    def test_paper_watcher_and_book(self):
        import bot
        r = bot.rules_for(SOURCE)
        self.assertIn(SOURCE,bot.kmaker_names())
        self.assertFalse(bot.is_stopped(SOURCE))
        self.assertTrue(bot.is_hidden(SOURCE))
        self.assertFalse(bot.push_allowed(SOURCE))
        self.assertTrue(bot.CFG["tracks"][SOURCE]["comparison_only"])
        self.assertEqual((r["min_spot_z"],r["min_usd_z"],r["usd_per_order"]),(2.,2.3,6))
        self.assertEqual(bot.CFG["tracks"][SOURCE]["refill"],False)
        time = dt.datetime(2026,12,20,18,42,tzinfo=UTC)
        market = dict(ticker="KXBTC15M-TEST",close_time="2026-12-20T18:45:00Z",floor_strike=1)
        with patch.object(bot,"load",return_value={}):
            tracks = {SOURCE:bot.load_tracks()[SOURCE]}
        saved = []
        with patch.multiple(bot, now=lambda:time, iso=lambda x=None:(x or time).isoformat(),
                            kmaker_open_markets=lambda series,*a:[market] if series=="KXBTC15M" else [],
                            kalshi_book_sides=lambda k:{"yes":[(.979,10)],"no":[(.019,8)]},
                            kmaker_z=lambda *a,**kw:2.31,log_event=lambda e:saved.append(dict(e,ts=time.isoformat()))):
            bot.kmaker_place(tracks,[SOURCE])
            bot.kmaker_place(tracks,[SOURCE])
        self.assertEqual(len(saved),1)
        self.assertEqual(saved[0]["price"],.98)
        self.assertAlmostEqual(tracks[SOURCE]["cash"],294.12)
        self.assertEqual(len(score(orders(saved,tracks[SOURCE]),"98")["pending"]),1)
        trades=[dict(created_time="2026-12-20T18:43:00Z",taker_side="no",yes_price_dollars=".979",count_fp="2")]
        with patch.multiple(bot,now=lambda:time+dt.timedelta(minutes=5),iso=lambda:"2026-12-20T18:47:00Z",
                           kalshi_market=lambda k:{"result":"yes"},kalshi_trades=lambda *a:(trades,True),
                           log_event=lambda e:None,push_allowed=lambda n:False):
            bot.kmaker_settle(tracks,[SOURCE])
        self.assertAlmostEqual(score(orders(saved,tracks[SOURCE]),"two")["net"],.04)
        self.assertAlmostEqual(tracks[SOURCE]["cash"],300.04)


if __name__ == "__main__":
    unittest.main()
