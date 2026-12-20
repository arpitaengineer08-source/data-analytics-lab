import sys
import unittest
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from analyze import month_end_metrics, cohort_retention


class RevenueMetricTests(unittest.TestCase):
    def setUp(self):
        self.data = pd.DataFrame({
            "customer_id": ["A", "B"],
            "segment": ["SMB", "SMB"],
            "plan": ["Starter", "Growth"],
            "start_date": ["2024-01-01", "2024-02-01"],
            "end_date": ["2024-03-15", None],
            "monthly_price": [50.0, 100.0],
        })

    def test_month_end_active_and_mrr(self):
        result = month_end_metrics(self.data)
        jan = result[result.month_end == pd.Timestamp("2024-01-31")].iloc[0]
        feb = result[result.month_end == pd.Timestamp("2024-02-29")].iloc[0]
        mar = result[result.month_end == pd.Timestamp("2024-03-31")].iloc[0]
        self.assertEqual(jan.active_customers, 1)
        self.assertEqual(feb.active_customers, 2)
        self.assertEqual(feb.mrr, 150.0)
        self.assertEqual(mar.active_customers, 1)

    def test_cohort_retention_starts_at_one(self):
        result = cohort_retention(self.data)
        first = result.sort_values(["cohort_month", "month_end"]).groupby("cohort_month").first()
        self.assertTrue((first.retention_rate == 1.0).all())


if __name__ == "__main__":
    unittest.main()
