import copy, unittest
from paper import fee, signals, execute

def fixture():
    return dict(asset='BTC',end=1180,id='sim',z=1,sigma=.0001,v=1,mom=.1,
                **{'-30':[.39,.59,100,100,969],'0':[.39,.59,100,100,999],
                   '2':[.39,.60,100,100,1001]})

class PaperTests(unittest.TestCase):
    def test_signal_uses_only_past(self):
        x=fixture()
        original=list(signals(x))
        self.assertIn('gaussian',[s['model'] for s in original])
        del x['2']
        self.assertEqual(original,list(signals(x)))
        x['0'][4]=1000.01
        self.assertEqual([],list(signals(x)))
    def test_volume_limit_and_age(self):
        x=fixture()
        s=next(s for s in signals(x) if s['model']=='gaussian')
        p,f=execute(x,s,2,10,False)
        self.assertAlmostEqual(p,.4)
        self.assertAlmostEqual(f,.168)
        self.assertAlmostEqual(execute(x,s,2,10,True)[0],.41)
        for j,value in [(1,.58),(3,9),(4,999.5),(4,1002.1)]:
            bad=copy.deepcopy(x)
            bad['2'][j]=value
            self.assertIsNone(execute(bad,s,2,10,False))
    def test_no_side(self):
        x=fixture()
        x['z']=-2
        s=next(s for s in signals(x) if s['model']=='gaussian')
        self.assertEqual('no',s['side'])
        self.assertAlmostEqual(.61,execute(x,s,2,10,False)[0])
        self.assertAlmostEqual(fee(.5,10),.175)
if __name__=='__main__':unittest.main()
