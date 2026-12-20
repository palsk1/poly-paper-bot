import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from . import collect, model, card


class BTC60(unittest.TestCase):
    def setUp(self):
        self.r = dict(ticker="test",d=100,strike=100,spot=110,sigma=.001,first=[.45,.50,30,30,100],
                      later=[[.48,.51,20,20,102],[.4,.60,20,20,105],[.5,.51,10,10,105.1]])
        self.s = model.signal(self.r)

    def test_price(self):
        self.assertEqual(self.s["side"],"yes")
        self.assertEqual(model.price(self.r,self.s,2),.49)
        self.assertIsNone(model.price(self.r,self.s,5))  # crossed
        self.r["later"][1]=[.39,.60,20,9,105]
        self.assertIsNone(model.price(self.r,self.s,5))
        self.r["later"][1]=[.4,.49,20,20,105]
        self.assertIsNone(model.price(self.r,self.s,5))  # above limit
        self.r["later"] = [[.40,.51,30,30,100]]
        self.assertIsNone(model.price(self.r,self.s,2))
        self.assertIsNone(model.signal(dict(self.r,first=[.45,.5,20,20,97])))
        self.assertEqual(model.fee(.5),.18)
        self.assertEqual(model.signal(dict(self.r,spot=90))["side"],"no")

    def test_either_side(self):
        tape=[(4750,.61,10,"no"),(5000,.61,9,"no"),(5249,.65,1,"no"),
              (5250,.60,7,"no"),(5100,.40,20,"no"),(5100,.10,80,"yes")]
        self.assertEqual(model.evidence(tape,dict(side="no",limit=.40)),{"250":10,"1000":10})
        self.assertEqual(model.evidence(tape,self.s)["250"],0)

    def test_volume_is_diagnostic(self):
        self.r["later"][1]=[.3,.60,20,20,105]
        raw=dict(rows=[self.r],seen=["test"])
        def replay(tape):
            return model.score(raw,dict(test="yes"),["test"],lambda *_:tape)
        a = replay(None)
        b = replay([(4900,.45,10,"yes"),(5000,.45,10,"yes")])
        self.assertTrue(collect.incomplete(a))
        self.assertFalse(collect.incomplete(b))
        self.assertEqual(list(model.trades(a,5)),list(model.trades(b,5)))
        self.assertEqual(len(list(model.trades(b,5,True,250))),1)
        self.assertEqual(len(list(model.trades(b,5,False,250))),0)
        b["orders"][0]["result"]=None
        self.assertTrue(collect.incomplete(b))
        self.assertEqual(list(model.trades(b)),[])

    def test_refresh(self):
        sample=model.score(dict(rows=[self.r],seen=["test"]),{"test":"yes"},["test"],lambda *_:[])
        with tempfile.TemporaryDirectory() as td, patch.object(collect,"replay",return_value=sample):
            f=Path(td)/"test.json"
            start=collect.START
            collect.refresh(start,f)
            self.assertFalse(f.exists())
            self.assertIn("First results due",card.render(start,f))
            for n in range(1,31):
                today=start+dt.timedelta(days=n)
                collect.refresh(today,f)
            self.assertEqual(len(json.loads(f.read_text())["days"]),30)
            html=card.render(today,f)
            self.assertIn("30/30 days",html)
            self.assertIn("30 settled",html)
            self.assertIn("Did not meet",html)
            self.assertEqual(len(collect.due(today+dt.timedelta(days=50))),30)
