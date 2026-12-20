"""Generate exploratory summaries and charts for Customer 360 analytics."""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def run_eda(
    transactions_path: str | Path,
    customers_path: str | Path,
    output_dir: str | Path,
) -> dict[str, pd.DataFrame]:
    transactions = pd.read_csv(transactions_path, parse_dates=["InvoiceDate"])
    customers = pd.read_csv(customers_path, parse_dates=["first_purchase", "last_purchase"])
    output = Path(output_dir)
    charts = output / "charts"
    output.mkdir(parents=True, exist_ok=True)
    charts.mkdir(parents=True, exist_ok=True)

    monthly = (
        transactions.assign(month=transactions["InvoiceDate"].dt.to_period("M").astype(str))
        .groupby("month", as_index=False)
        .agg(revenue=("Revenue", "sum"), orders=("InvoiceNo", "nunique"))
    )
    country = (
        transactions.groupby("Country", as_index=False)
        .agg(revenue=("Revenue", "sum"), customers=("CustomerID", "nunique"))
        .sort_values("revenue", ascending=False)
        .head(10)
    )
    segment = (
        customers.groupby("segment", as_index=False)
        .agg(customers=("CustomerID", "nunique"), revenue=("revenue", "sum"))
        .sort_values("revenue", ascending=False)
    )
    overview = pd.DataFrame([{
        "transaction_lines": len(transactions),
        "orders": transactions["InvoiceNo"].nunique(),
        "customers": customers["CustomerID"].nunique(),
        "revenue": transactions["Revenue"].sum(),
        "average_order_value": transactions["Revenue"].sum() / transactions["InvoiceNo"].nunique(),
        "repeat_customer_rate_pct": 100 * customers["orders"].ge(2).mean(),
    }])

    summaries = {
        "overview": overview,
        "monthly_trends": monthly,
        "top_countries": country,
        "customer_segments": segment,
    }
    for name, frame in summaries.items():
        frame.to_csv(output / f"{name}.csv", index=False)

    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(monthly["month"], monthly["revenue"], marker="o")
    ax.set(title="Monthly Revenue Trend", xlabel="Invoice month", ylabel="Revenue")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    fig.savefig(charts / "monthly_revenue.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.barh(country["Country"].iloc[::-1], country["revenue"].iloc[::-1])
    ax.set(title="Top 10 Countries by Revenue", xlabel="Revenue", ylabel="Country")
    fig.tight_layout()
    fig.savefig(charts / "top_countries_revenue.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(segment["segment"], segment["revenue"])
    ax.set(title="Revenue by Customer Segment", xlabel="RFM Segment", ylabel="Revenue")
    ax.tick_params(axis="x", rotation=25)
    fig.tight_layout()
    fig.savefig(charts / "segment_revenue.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(customers["recency_days"], bins=30)
    ax.set(title="Customer Recency Distribution", xlabel="Days since last purchase", ylabel="Customers")
    fig.tight_layout()
    fig.savefig(charts / "customer_recency.png", dpi=160)
    plt.close(fig)

    return summaries


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--transactions", default="projects/customer-360-lifetime-value/outputs/clean_transactions.csv")
    parser.add_argument("--customers", default="projects/customer-360-lifetime-value/outputs/customer_360.csv")
    parser.add_argument("--output-dir", default="projects/customer-360-lifetime-value/outputs/eda")
    args = parser.parse_args()
    summaries = run_eda(args.transactions, args.customers, args.output_dir)
    print("EDA complete. Overview:")
    print(summaries["overview"].to_string(index=False))


if __name__ == "__main__":
    main()
