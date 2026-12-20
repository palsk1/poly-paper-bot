import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from . import account as a, card, collect


def order(w=0,win=True,up=False,price=.70,volume=100):
    return dict(w=w,sec=120,up=up,cap=.81,result=up if win else not up,
                fills={"5":dict(price=price,volume=volume)})


def day(*orders):
    return dict(coverage=275,rounds=288,orders=list(orders))


class Down(unittest.TestCase):
    def test_depth_control_only_filters_at_decision(self):
        x,y,z=order(),order(300),order(600,up=True)
        x.update(depth=99)
        y.update(depth=100)
        z.update(depth=120)
        x["fills"]["5"]["depth"]=150
        y["fills"]["5"]["depth"]=20
        d={"a":day(x,y,z)}
        deep=card.deep_quotes(d)
        self.assertEqual([o["w"] for o in deep["a"]["orders"]],[300,600])
        self.assertEqual(a.account(deep,bank=300)["buys"],1)
        self.assertEqual(a.account(deep,up=True,bank=300)["buys"],1)
        self.assertEqual(a.account(d,bank=300)["buys"],2)

    def test_account(self):
        x=day(order(),order(300,False),order(600,True,True))
        y=a.account({"a":x},bank=30)
        self.assertEqual(y["buys"],2)
        self.assertEqual(y["wins"],1)
        self.assertAlmostEqual(y["net"],10-2*a.charge(.70))
        self.assertAlmostEqual(y["peak_lock"],2*a.charge(.81))
        self.assertEqual(a.account({"a":x},up=True)["buys"],1)
        self.assertEqual(a.account({"a":x},bank=10)["blocked"],1)

    def test_misses(self):
        o=order()
        o["fills"]={}
        x={"a":day(o,order(300),order(600))}
        y=a.account(x,bank=10)
        self.assertEqual((y["missed"],y["blocked"],y["buys"]),(1,1,1))
        o=order()
        o["result"]=None
        x={"a":day(o,order(600))}
        self.assertTrue(a.thin(x["a"]))
        self.assertEqual(a.account(x,bank=10)["buys"],0)
        self.assertEqual(a.account(x,bank=10)["pending"],1)

    def test_future_trades_do_not_filter_account(self):
        x={"a":day(order(volume=0))}
        self.assertEqual(a.account(x)["buys"],1)
        self.assertEqual(a.account(x,mode="volume")["buys"],0)
        self.assertEqual(a.account(x,delay=7)["buys"],0)
        self.assertAlmostEqual(a.account(x,mode="limit")["cost"],a.charge(.81))

    def test_calendar_and_render(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"test.json"
            self.assertIn("Waiting for first",card.render(a.START,p))
            self.assertIn("pending",card.preview(p))
            with patch.object(collect,"replay",return_value=day(order())):
                today=a.START+dt.timedelta(days=1)
                collect.refresh(today,p)
                collect.refresh(today,p)
            self.assertEqual(len(json.loads(p.read_bytes())["days"]),1)
            html=card.render(today,p)
            self.assertIn("1/30",html)
            self.assertIn("Wins 1",html)
            self.assertEqual(len(a.due(a.START+dt.timedelta(days=45))),30)

    def test_resolved_false_is_down(self):
        o=order()
        data=dict(rounds=288,coverage=280,outcomes={"0":False},orders=[o])
        x=collect.score(data,repair=False)
        self.assertEqual(a.account({"a":x})["wins"],1)
        self.assertFalse(a.thin(x))
