"""Unit tests for the retail data preparation logic."""

import importlib.util
import unittest
from pathlib import Path

import pandas as pd

SCRIPT = Path(__file__).resolve().parents[1] / "src" / "analyze_retail.py"
SPEC = importlib.util.spec_from_file_location("retail_analysis", SCRIPT)
ANALYSIS = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(ANALYSIS)


class PrepareDataTests(unittest.TestCase):
    def setUp(self):
        self.raw = pd.DataFrame(
            [
                ["100001", "A1", "ITEM A", 2, "2011-01-01 10:00:00", 5.0, 12345, "United Kingdom"],
                ["100001", "A1", "ITEM A", 2, "2011-01-01 10:00:00", 5.0, 12345, "United Kingdom"],
                ["C100002", "B1", "RETURN", -1, "2011-01-02 10:00:00", 3.0, 12345, "United Kingdom"],
                ["100003", "C1", "FREE", 1, "2011-01-03 10:00:00", 0.0, None, "France"],
            ],
            columns=[
                "InvoiceNo", "StockCode", "Description", "Quantity",
                "InvoiceDate", "UnitPrice", "CustomerID", "Country",
            ],
        )

    def test_removes_duplicates_and_non_sales_rows(self):
        sales, counts = ANALYSIS.prepare_data(self.raw)
        self.assertEqual(len(sales), 1)
        self.assertEqual(float(sales.iloc[0]["Revenue"]), 10.0)
        self.assertEqual(counts["exact_duplicates_removed"], 1)
        self.assertEqual(counts["sales_rows_retained"], 1)

    def test_creates_month_field(self):
        sales, _ = ANALYSIS.prepare_data(self.raw)
        self.assertEqual(sales.iloc[0]["InvoiceMonth"], "2011-01")


if __name__ == "__main__":
    unittest.main()
