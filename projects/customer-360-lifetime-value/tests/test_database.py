import pandas as pd

from src.build_database import build_database


def test_build_database_creates_customer_tables_and_views(tmp_path):
    transactions = pd.DataFrame([
        {"CustomerID": 1, "InvoiceNo": "10", "InvoiceDate": "2011-01-05",
         "Revenue": 20.0, "Quantity": 2, "UnitPrice": 10.0, "StockCode": "A",
         "Description": "Alpha", "Country": "UK"},
        {"CustomerID": 1, "InvoiceNo": "10", "InvoiceDate": "2011-01-05",
         "Revenue": 5.0, "Quantity": 1, "UnitPrice": 5.0, "StockCode": "B",
         "Description": "Beta", "Country": "UK"},
        {"CustomerID": 1, "InvoiceNo": "11", "InvoiceDate": "2011-02-05",
         "Revenue": 10.0, "Quantity": 1, "UnitPrice": 10.0, "StockCode": "A",
         "Description": "Alpha", "Country": "UK"},
        {"CustomerID": 1, "InvoiceNo": "11", "InvoiceDate": "2011-02-05",
         "Revenue": 5.0, "Quantity": 1, "UnitPrice": 5.0, "StockCode": "B",
         "Description": "Beta", "Country": "UK"},
        {"CustomerID": 2, "InvoiceNo": "12", "InvoiceDate": "2011-01-10",
         "Revenue": 15.0, "Quantity": 3, "UnitPrice": 5.0, "StockCode": "B",
         "Description": "Beta", "Country": "France"},
        {"CustomerID": 3, "InvoiceNo": "13", "InvoiceDate": "2011-02-10",
         "Revenue": 12.0, "Quantity": 2, "UnitPrice": 6.0, "StockCode": "C",
         "Description": "Gamma", "Country": "France"},
    ])
    customers = pd.DataFrame([
        {"CustomerID": 1, "orders": 2, "revenue": 40.0, "segment": "Champions",
         "estimated_12m_clv": 12.0, "recency_days": 1},
        {"CustomerID": 2, "orders": 1, "revenue": 15.0, "segment": "Hibernating",
         "estimated_12m_clv": 3.0, "recency_days": 20},
        {"CustomerID": 3, "orders": 1, "revenue": 12.0, "segment": "Potential Loyalists",
         "estimated_12m_clv": 4.0, "recency_days": 5},
    ])
    tx_path = tmp_path / "transactions.csv"
    cust_path = tmp_path / "customers.csv"
    db_path = tmp_path / "customer.duckdb"
    transactions.to_csv(tx_path, index=False)
    customers.to_csv(cust_path, index=False)

    build_database(tx_path, cust_path, db_path)

    import duckdb
    con = duckdb.connect(str(db_path), read_only=True)
    try:
        assert con.execute("SELECT COUNT(*) FROM customer_360").fetchone()[0] == 3
        assert con.execute("SELECT repeat_customers FROM repeat_purchase_summary").fetchone()[0] == 1
        assert con.execute("SELECT COUNT(*) FROM monthly_customer_cohorts").fetchone()[0] == 3
        jan_retention = con.execute("""
            SELECT retention_rate_pct FROM monthly_customer_cohorts
            WHERE cohort_month = DATE '2011-01-01'
              AND activity_month = DATE '2011-02-01'
        """).fetchone()[0]
        assert jan_retention == 50.0
        assert con.execute("""
            SELECT MIN(retention_rate_pct), MAX(retention_rate_pct)
            FROM monthly_customer_cohorts
        """).fetchone() == (50.0, 100.0)
        assert con.execute("SELECT COUNT(*) FROM customer_revenue_concentration").fetchone()[0] == 3
        product = con.execute("""
            SELECT units_sold, revenue FROM product_performance WHERE StockCode = 'A'
        """).fetchone()
        assert product == (3, 30.0)
        affinity = con.execute("""
            SELECT shared_orders, confidence_a_to_b_pct, confidence_b_to_a_pct
            FROM product_affinity WHERE product_a = 'A' AND product_b = 'B'
        """).fetchone()
        assert affinity == (2, 100.0, 66.67)
    finally:
        con.close()
