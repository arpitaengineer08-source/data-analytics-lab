"""Export clean, model-ready CSV tables for Power BI."""
from __future__ import annotations

import argparse
from pathlib import Path

import duckdb

from src.market_basket import mine_association_rules


def export_powerbi(database_path: str | Path, output_dir: str | Path) -> list[Path]:
    database_path = Path(database_path)
    if not database_path.exists():
        raise FileNotFoundError(
            f"DuckDB database not found: {database_path}. Run src/build_database.py first."
        )
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    exports = {
        "Customer360.csv": "SELECT * FROM customer_360",
        "Transactions.csv": "SELECT * FROM clean_transactions",
        "SegmentSummary.csv": "SELECT * FROM customer_segment_summary",
        "RepeatPurchaseSummary.csv": "SELECT * FROM repeat_purchase_summary",
        "MonthlyCohorts.csv": "SELECT * FROM monthly_customer_cohorts",
        "RevenueConcentration.csv": "SELECT * FROM customer_revenue_concentration",
        "ProductPerformance.csv": "SELECT * FROM product_performance",
        "ProductAffinity.csv": "SELECT * FROM product_affinity",
    }
    con = duckdb.connect(str(database_path), read_only=True)
    paths = []
    try:
        for filename, query in exports.items():
            target = output_dir / filename
            con.execute(query).df().to_csv(target, index=False)
            paths.append(target)

        transactions = con.execute("SELECT * FROM clean_transactions").df()
        rules = mine_association_rules(
            transactions, min_support_count=2, min_confidence=0.10
        )
        rules_path = output_dir / "MarketBasketRules.csv"
        rules.to_csv(rules_path, index=False)
        paths.append(rules_path)
    finally:
        con.close()
    return paths


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", default="projects/customer-360-lifetime-value/outputs/customer360.duckdb")
    parser.add_argument("--output-dir", default="projects/customer-360-lifetime-value/outputs/powerbi")
    args = parser.parse_args()
    for path in export_powerbi(args.database, args.output_dir):
        print(f"Exported {path}")


if __name__ == "__main__":
    main()
