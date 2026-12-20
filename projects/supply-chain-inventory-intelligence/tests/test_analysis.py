import sys
from pathlib import Path
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from run_analysis import generate_data, build_metrics


class InventoryAnalyticsTests(unittest.TestCase):
    def test_generator_is_reproducible(self):
        a = generate_data(seed=7, days=10)
        b = generate_data(seed=7, days=10)
        self.assertTrue(a.equals(b))

    def test_expected_grain_and_nonnegative_units(self):
        data = generate_data(seed=3, days=5)
        self.assertEqual(len(data), 24 * 4 * 5)
        self.assertTrue((data[["demand_units", "fulfilled_units", "closing_stock"]] >= 0).all().all())

    def test_metrics_cover_all_sku_warehouse_pairs(self):
        data = generate_data(seed=2, days=20)
        metrics = build_metrics(data)
        self.assertEqual(len(metrics), 24 * 4)
        self.assertTrue(metrics["days_of_cover"].ge(0).all())
        self.assertTrue(metrics["risk_tier"].isin(["High", "Medium", "Low"]).all())
        self.assertTrue(metrics["service_level_pct"].between(0, 100).all())


if __name__ == "__main__":
    unittest.main()
