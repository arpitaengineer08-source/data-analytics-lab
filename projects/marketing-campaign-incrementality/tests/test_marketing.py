import sys, unittest
from pathlib import Path
import pandas as pd
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from analyze import channel_metrics, experiment_metrics

class MarketingTests(unittest.TestCase):
    def test_channel_roas_and_cpa(self):
        x=pd.DataFrame({"channel":["A","A"],"user_id":["1","2"],"converted":[1,0],
                        "revenue":[100,0],"allocated_cost":[20,20]})
        r=channel_metrics(x).iloc[0]
        self.assertAlmostEqual(r.roas,2.5)
        self.assertAlmostEqual(r.cpa,40)
    def test_experiment_lift(self):
        x=pd.DataFrame({"treatment":[0]*100+[1]*100,"converted":[0]*90+[1]*10+[0]*80+[1]*20})
        r=experiment_metrics(x).iloc[0]
        self.assertAlmostEqual(r.absolute_lift,0.1)
        self.assertGreater(r.ci95_upper,r.ci95_lower)

if __name__=="__main__": unittest.main()
