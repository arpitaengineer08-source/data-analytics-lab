"""Create a DuckDB database and reusable customer analytics views."""
from __future__ import annotations

import argparse
from pathlib import Path

import duckdb


def build_database(
    transactions_path: str | Path,
    customers_path: str | Path,
    database_path: str | Path,
) -> Path:
    transactions_path = Path(transactions_path)
    customers_path = Path(customers_path)
    database_path = Path(database_path)
    for path in (transactions_path, customers_path):
        if not path.exists():
            raise FileNotFoundError(f"Required pipeline output not found: {path}")

    database_path.parent.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(database_path))
    try:
        con.execute(
            "CREATE OR REPLACE TABLE clean_transactions AS "
            "SELECT * FROM read_csv_auto(?, header=true)",
            [str(transactions_path)],
        )
        con.execute(
            "CREATE OR REPLACE TABLE customer_360 AS "
            "SELECT * FROM read_csv_auto(?, header=true)",
            [str(customers_path)],
        )
        con.execute("""
            CREATE OR REPLACE VIEW customer_segment_summary AS
            SELECT segment, COUNT(*) AS customers,
                   ROUND(SUM(revenue), 2) AS revenue,
                   ROUND(AVG(revenue), 2) AS avg_customer_revenue,
                   ROUND(AVG(estimated_12m_clv), 2) AS avg_estimated_12m_clv
            FROM customer_360 GROUP BY segment
        """)
        con.execute("""
            CREATE OR REPLACE VIEW repeat_purchase_summary AS
            SELECT COUNT(*) AS total_customers,
                   COUNT(*) FILTER (WHERE orders >= 2) AS repeat_customers,
                   ROUND(100.0 * COUNT(*) FILTER (WHERE orders >= 2)
                         / NULLIF(COUNT(*), 0), 2) AS repeat_customer_rate_pct
            FROM customer_360
        """)
        con.execute("""
            CREATE OR REPLACE VIEW monthly_customer_cohorts AS
            WITH customer_months AS (
                SELECT CustomerID,
                       DATE_TRUNC('month', InvoiceDate)::DATE AS activity_month,
                       MIN(DATE_TRUNC('month', InvoiceDate)::DATE)
                           OVER (PARTITION BY CustomerID) AS cohort_month
                FROM clean_transactions
                GROUP BY CustomerID, DATE_TRUNC('month', InvoiceDate)::DATE
            )
            , cohort_sizes AS (
                SELECT cohort_month, COUNT(DISTINCT CustomerID) AS cohort_size
                FROM customer_months
                WHERE activity_month = cohort_month
                GROUP BY cohort_month
            )
            SELECT cm.cohort_month, cm.activity_month,
                   DATE_DIFF('month', cm.cohort_month, cm.activity_month) AS month_number,
                   COUNT(DISTINCT cm.CustomerID) AS active_customers,
                   cs.cohort_size,
                   ROUND(
                       100.0 * COUNT(DISTINCT cm.CustomerID)
                       / NULLIF(cs.cohort_size, 0), 2
                   ) AS retention_rate_pct
            FROM customer_months cm
            JOIN cohort_sizes cs USING (cohort_month)
            GROUP BY cm.cohort_month, cm.activity_month, cs.cohort_size
        """)
        con.execute("""
            CREATE OR REPLACE VIEW customer_revenue_concentration AS
            SELECT CustomerID, revenue,
                   SUM(revenue) OVER (ORDER BY revenue DESC, CustomerID
                       ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)
                       / NULLIF(SUM(revenue) OVER (), 0) AS cumulative_revenue_share
            FROM customer_360
        """)
    finally:
        con.close()
    return database_path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--transactions", default="projects/customer-360-lifetime-value/outputs/clean_transactions.csv")
    parser.add_argument("--customers", default="projects/customer-360-lifetime-value/outputs/customer_360.csv")
    parser.add_argument("--database", default="projects/customer-360-lifetime-value/outputs/customer360.duckdb")
    args = parser.parse_args()
    path = build_database(args.transactions, args.customers, args.database)
    print(f"DuckDB database created: {path}")


if __name__ == "__main__":
    main()
