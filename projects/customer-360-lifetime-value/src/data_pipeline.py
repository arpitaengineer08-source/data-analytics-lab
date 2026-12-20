"""Build a validated customer-level analytics table from UCI Online Retail data."""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


REQUIRED_COLUMNS = {
    "InvoiceNo", "StockCode", "Description", "Quantity",
    "InvoiceDate", "UnitPrice", "CustomerID", "Country",
}


def load_transactions(path: str | Path) -> pd.DataFrame:
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}. Download the UCI Online Retail workbook "
            "and place it at this path."
        )
    frame = pd.read_excel(path)
    missing = REQUIRED_COLUMNS.difference(frame.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")
    return frame


def clean_transactions(frame: pd.DataFrame) -> pd.DataFrame:
    """Remove unusable/cancelled records and derive line revenue."""
    data = frame.copy()
    data["InvoiceNo"] = data["InvoiceNo"].astype("string").str.strip()
    data["CustomerID"] = pd.to_numeric(data["CustomerID"], errors="coerce")
    data["Quantity"] = pd.to_numeric(data["Quantity"], errors="coerce")
    data["UnitPrice"] = pd.to_numeric(data["UnitPrice"], errors="coerce")
    data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"], errors="coerce")

    data = data.dropna(subset=["InvoiceNo", "CustomerID", "Quantity", "UnitPrice", "InvoiceDate"])
    data = data[
        (data["Quantity"] > 0)
        & (data["UnitPrice"] > 0)
        & (~data["InvoiceNo"].str.upper().str.startswith("C", na=False))
    ].copy()

    data["CustomerID"] = data["CustomerID"].astype("int64")
    data["Revenue"] = data["Quantity"] * data["UnitPrice"]
    data = data.drop_duplicates()
    return data.sort_values(["InvoiceDate", "InvoiceNo"]).reset_index(drop=True)


def build_customer_360(transactions: pd.DataFrame) -> pd.DataFrame:
    """Create one row per customer, RFM scores, segments, and an assumed CLV baseline."""
    if transactions.empty:
        raise ValueError("No valid transactions remain after cleaning.")

    snapshot_date = transactions["InvoiceDate"].max().normalize() + pd.Timedelta(days=1)
    grouped = transactions.groupby("CustomerID", as_index=False).agg(
        first_purchase=("InvoiceDate", "min"),
        last_purchase=("InvoiceDate", "max"),
        orders=("InvoiceNo", "nunique"),
        units=("Quantity", "sum"),
        revenue=("Revenue", "sum"),
        countries=("Country", "nunique"),
        products=("StockCode", "nunique"),
    )
    grouped["recency_days"] = (snapshot_date - grouped["last_purchase"].dt.normalize()).dt.days
    grouped["customer_age_days"] = (
        grouped["last_purchase"].dt.normalize() - grouped["first_purchase"].dt.normalize()
    ).dt.days
    grouped["avg_order_value"] = grouped["revenue"] / grouped["orders"]
    grouped["purchase_frequency_per_year"] = (
        grouped["orders"] / (grouped["customer_age_days"].clip(lower=1) / 365.25)
    )
    grouped["purchase_frequency_per_year"] = grouped["purchase_frequency_per_year"].replace(
        [np.inf, -np.inf], np.nan
    ).fillna(grouped["orders"])

    # Rank-based quantiles remain stable when values tie; adapt for tiny samples.
    def quantile_score(values: pd.Series, higher_is_better: bool = True) -> pd.Series:
        bins = min(5, len(values))
        ranks = values.rank(method="first", ascending=higher_is_better)
        return pd.qcut(ranks, q=bins, labels=list(range(1, bins + 1))).astype(int)

    grouped["R_score"] = quantile_score(grouped["recency_days"], higher_is_better=False)
    grouped["F_score"] = quantile_score(grouped["orders"])
    grouped["M_score"] = quantile_score(grouped["revenue"])
    grouped["RFM_score"] = grouped[["R_score", "F_score", "M_score"]].sum(axis=1)

    conditions = [
        (grouped["R_score"] >= 4) & (grouped["F_score"] >= 4) & (grouped["M_score"] >= 4),
        (grouped["R_score"] >= 3) & (grouped["F_score"] >= 3),
        (grouped["R_score"] <= 2) & (grouped["F_score"] >= 3),
        (grouped["R_score"] <= 2) & (grouped["F_score"] <= 2),
    ]
    grouped["segment"] = np.select(
        conditions,
        ["Champions", "Loyal Customers", "At Risk", "Hibernating"],
        default="Potential Loyalists",
    )

    # Transparent baseline: 12-month revenue opportunity, not a fitted CLV model.
    # Assumptions: 12-month horizon, 70% retention proxy, 30% gross margin.
    grouped["estimated_12m_clv"] = (
        grouped["avg_order_value"]
        * grouped["purchase_frequency_per_year"]
        * 0.70
        * 0.30
    )
    grouped["analysis_snapshot_date"] = snapshot_date
    return grouped.sort_values("revenue", ascending=False).reset_index(drop=True)


def run(input_path: str | Path, output_dir: str | Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    raw = load_transactions(input_path)
    clean = clean_transactions(raw)
    customers = build_customer_360(clean)
    clean.to_csv(output_dir / "clean_transactions.csv", index=False)
    customers.to_csv(output_dir / "customer_360.csv", index=False)
    return clean, customers


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="data/Online Retail.xlsx")
    parser.add_argument("--output-dir", default="projects/customer-360-lifetime-value/outputs")
    args = parser.parse_args()
    transactions, customers = run(args.input, args.output_dir)
    print(f"Valid transaction lines: {len(transactions):,}")
    print(f"Unique customers: {customers['CustomerID'].nunique():,}")
    print(f"Customer 360 saved to: {Path(args.output_dir) / 'customer_360.csv'}")


if __name__ == "__main__":
    main()
