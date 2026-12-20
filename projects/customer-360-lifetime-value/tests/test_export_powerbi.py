import pandas as pd
import pytest

from src.export_powerbi import export_powerbi


def test_export_powerbi_requires_existing_database(tmp_path):
    with pytest.raises(FileNotFoundError):
        export_powerbi(tmp_path / "missing.duckdb", tmp_path / "out")


def test_export_powerbi_writes_all_model_tables(tmp_path):
    import duckdb
    db = tmp_path / "test.duckdb"
    con = duckdb.connect(str(db))
    try:
        con.execute("CREATE TABLE customer_360 AS SELECT 1 AS CustomerID, 10.0 AS revenue")
        con.execute("CREATE TABLE clean_transactions AS SELECT * FROM (VALUES ('1', 'A', 'Alpha'), ('1', 'B', 'Beta'), ('2', 'A', 'Alpha'), ('2', 'B', 'Beta')) AS t(InvoiceNo, StockCode, Description)")
        con.execute("CREATE VIEW customer_segment_summary AS SELECT 'Champions' AS segment")
        con.execute("CREATE VIEW repeat_purchase_summary AS SELECT 1 AS total_customers")
        con.execute("CREATE VIEW monthly_customer_cohorts AS SELECT DATE '2011-01-01' AS cohort_month, 0 AS month_number")
        con.execute("CREATE VIEW customer_revenue_concentration AS SELECT 1 AS CustomerID, 1.0 AS cumulative_revenue_share")
        con.execute("CREATE VIEW product_performance AS SELECT 'A' AS StockCode, 2 AS units_sold, 10.0 AS revenue")
        con.execute("CREATE VIEW product_affinity AS SELECT 'A' AS product_a, 'B' AS product_b, 2 AS shared_orders")
    finally:
        con.close()

    paths = export_powerbi(db, tmp_path / "exports")
    assert len(paths) == 9
    assert all(path.exists() for path in paths)
    assert pd.read_csv(tmp_path / "exports" / "Customer360.csv").iloc[0]["CustomerID"] == 1
    assert pd.read_csv(tmp_path / "exports" / "ProductPerformance.csv").iloc[0]["StockCode"] == "A"
    rules = pd.read_csv(tmp_path / "exports" / "MarketBasketRules.csv")
    assert len(rules) == 2
    assert set(rules["lift"]) == {1.0}
