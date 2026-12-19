import unittest
import pandas as pd
from src.cohort_analysis import build_cohorts

class CohortTests(unittest.TestCase):
    def test_cohort_retention_baseline_is_one(self):
        frame=pd.DataFrame({
            "CustomerID":[1,1,2,2,3],
            "CohortMonth":pd.PeriodIndex(["2024-01","2024-01","2024-01","2024-02","2024-02"],freq="M"),
            "CohortIndex":[1,2,1,1,2]
        })
        long,pivot=build_cohorts(frame)
        baseline=long[long.CohortIndex==1]
        self.assertTrue((baseline.RetentionRate==1).all())
        self.assertEqual(int(baseline.Customers.sum()),3)
        self.assertAlmostEqual(float(pivot.loc["2024-01",2]),0.5)

if __name__=="__main__": unittest.main()
