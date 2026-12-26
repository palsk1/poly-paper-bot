import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from cards import START, dates_due, render
import collect


class Cards(unittest.TestCase):
    def test_calendar(self):
        self.assertEqual(dates_due(START), [])
        self.assertEqual(dates_due(START+dt.timedelta(days=1)), ['2026-12-21'])
        self.assertEqual(len(dates_due(dt.date(2028,1,1))), 30)

    def test_refresh_and_display(self):
        sample = dict(signals=2, pending=0, pending_any=False,
                      cases=dict.fromkeys(('1','2','3','5','limit'),-2),
                      fills=[dict(time='2026-12-21T11:57:00Z',price=.19,qty=10,fee=.1,net=-2)])
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'test.json'
            self.assertIn('First results',render(START,p))
            today=START+dt.timedelta(days=2)
            with patch('collect.subprocess.run'), patch('collect.score',return_value=dict(usable=170,expected=174,ML=sample,gaussian=sample)):
                collect.refresh(today,p)
                collect.refresh(today,p)
            self.assertEqual(len(json.loads(p.read_text())['days']),2)
            html=render(today,p)
            self.assertEqual(html.count('2 signals'),0)
            self.assertEqual(html.count('4 signals'),2)
            self.assertEqual(html.count('2 missed'),2)
            self.assertIn('170/174',html)
            self.assertNotIn('below 90%',html)
            self.assertIn('$0.20',html)
            self.assertIn('1 missing days',render(today+dt.timedelta(days=1),p))
            self.assertNotIn('4 signals',render(START,p))

if __name__=='__main__':
    unittest.main()
