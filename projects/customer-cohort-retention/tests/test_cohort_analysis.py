"""Unit tests for cohort retention calculations, loaded without package assumptions."""
import importlib.util
import unittest
from pathlib import Path

import pandas as pd

SCRIPT = Path(__file__).resolve().parents[1] / "src" / "cohort_analysis.py"
SPEC = importlib.util.spec_from_file_location("cohort_analysis", SCRIPT)
ANALYSIS = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(ANALYSIS)


class CohortTests(unittest.TestCase):
    def test_cohort_retention_baseline_is_one(self):
        frame = pd.DataFrame({
            "CustomerID": [1, 1, 2, 2, 3],
            "CohortMonth": pd.PeriodIndex(
                ["2024-01", "2024-01", "2024-01", "2024-02", "2024-02"], freq="M"
            ),
            "CohortIndex": [1, 2, 1, 1, 2],
        })
        long, pivot = ANALYSIS.build_cohorts(frame)
        baseline = long[long.CohortIndex == 1]
        self.assertTrue((baseline.RetentionRate == 1).all())
        self.assertEqual(int(baseline.Customers.sum()), 3)
        self.assertAlmostEqual(float(pivot.loc["2024-01", 2]), 0.5)


if __name__ == "__main__":
    unittest.main()
