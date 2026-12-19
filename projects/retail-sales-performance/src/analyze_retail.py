"""Reproducible analysis pipeline for the UCI Online Retail dataset."""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUTPUT = Path(__file__).resolve().parents[1] / "outputs"


def load_data(path: Path) -> pd.DataFrame:
    """Load the UCI Excel workbook and standardize column names."""
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}\n"
            "Download Online Retail from the UCI repository and pass its .xlsx path."
        )
    df = pd.read_excel(path, engine="openpyxl")
    df.columns = [str(c).strip().replace(" ", "") for c in df.columns]
    required = {
        "InvoiceNo", "StockCode", "Description", "Quantity",
        "InvoiceDate", "UnitPrice", "CustomerID", "Country",
    }
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")
    return df


def prepare_data(raw: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Clean rows and retain positive sales lines for the primary analysis."""
    df = raw.copy()
    original_rows = len(df)
    df["InvoiceNo"] = df["InvoiceNo"].astype("string").str.strip()
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
    for col in ["Quantity", "UnitPrice", "CustomerID"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    invalid_dates = int(df["InvoiceDate"].isna().sum())
    duplicate_rows = int(df.duplicated().sum())
    df = df.drop_duplicates()
    cancelled = df["InvoiceNo"].str.startswith("C", na=False)
    nonpositive = (df["Quantity"] <= 0) | (df["UnitPrice"] <= 0)
    invalid_numeric = df[["Quantity", "UnitPrice"]].isna().any(axis=1)
    excluded = cancelled | nonpositive | invalid_numeric | df["InvoiceDate"].isna()

    sales = df.loc[~excluded].copy()
    sales["Revenue"] = sales["Quantity"] * sales["UnitPrice"]
    sales["InvoiceMonth"] = sales["InvoiceDate"].dt.to_period("M").astype(str)
    sales["CustomerID"] = sales["CustomerID"].astype("Int64")
    sales["Country"] = sales["Country"].astype("string").str.strip()
    sales["Description"] = sales["Description"].astype("string").str.strip()

    counts = {
        "raw_rows": original_rows,
        "exact_duplicates_removed": duplicate_rows,
        "invalid_dates_in_deduplicated_data": invalid_dates,
        "cancelled_or_nonpositive_or_invalid_rows_excluded": int(excluded.sum()),
        "sales_rows_retained": len(sales),
        "rows_without_customer_id": int(sales["CustomerID"].isna().sum()),
    }
    return sales, counts


def build_summaries(sales: pd.DataFrame, output: Path) -> dict[str, pd.DataFrame]:
    monthly = (
        sales.groupby("InvoiceMonth", as_index=False)
        .agg(revenue=("Revenue", "sum"), orders=("InvoiceNo", "nunique"))
        .sort_values("InvoiceMonth")
    )
    countries = (
        sales.groupby("Country", as_index=False)
        .agg(revenue=("Revenue", "sum"), orders=("InvoiceNo", "nunique"))
        .sort_values("revenue", ascending=False)
    )
    products = (
        sales.groupby(["StockCode", "Description"], dropna=False, as_index=False)
        .agg(quantity=("Quantity", "sum"), revenue=("Revenue", "sum"))
        .sort_values("revenue", ascending=False)
        .head(20)
    )

    customer_sales = sales.dropna(subset=["CustomerID"]).copy()
    reference_date = customer_sales["InvoiceDate"].max().normalize() + pd.Timedelta(days=1)
    rfm = (
        customer_sales.groupby("CustomerID")
        .agg(
            recency_days=("InvoiceDate", lambda x: (reference_date - x.max().normalize()).days),
            frequency=("InvoiceNo", "nunique"),
            monetary=("Revenue", "sum"),
        )
        .reset_index()
        .sort_values("monetary", ascending=False)
    )

    summaries = {
        "monthly_revenue": monthly,
        "country_revenue": countries,
        "top_products": products,
        "customer_rfm": rfm,
    }
    output.mkdir(parents=True, exist_ok=True)
    for name, frame in summaries.items():
        frame.to_csv(output / f"{name}.csv", index=False)
    return summaries


def create_charts(summaries: dict[str, pd.DataFrame], output: Path) -> None:
    monthly = summaries["monthly_revenue"]
    if not monthly.empty:
        fig, ax = plt.subplots(figsize=(11, 5))
        ax.plot(monthly["InvoiceMonth"], monthly["revenue"], marker="o")
        ax.set(title="Monthly Gross Sales (Positive Invoice Lines)", xlabel="Invoice month", ylabel="Revenue")
        ax.tick_params(axis="x", rotation=45)
        ax.grid(alpha=0.25)
        fig.tight_layout()
        fig.savefig(output / "monthly_revenue.png", dpi=160)
        plt.close(fig)

    countries = summaries["country_revenue"].head(10).sort_values("revenue")
    if not countries.empty:
        fig, ax = plt.subplots(figsize=(9, 5))
        ax.barh(countries["Country"], countries["revenue"])
        ax.set(title="Top 10 Countries by Gross Sales", xlabel="Revenue", ylabel="Country")
        fig.tight_layout()
        fig.savefig(output / "top_countries.png", dpi=160)
        plt.close(fig)

    products = summaries["top_products"].head(10).sort_values("revenue")
    if not products.empty:
        labels = products["StockCode"].astype(str)
        fig, ax = plt.subplots(figsize=(9, 5))
        ax.barh(labels, products["revenue"])
        ax.set(title="Top 10 Products by Gross Sales", xlabel="Revenue", ylabel="Stock code")
        fig.tight_layout()
        fig.savefig(output / "top_products.png", dpi=160)
        plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze UCI Online Retail transactions.")
    parser.add_argument("--input", type=Path, default=ROOT / "data" / "Online Retail.xlsx")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    raw = load_data(args.input)
    sales, counts = prepare_data(raw)
    summaries = build_summaries(sales, args.output)
    create_charts(summaries, args.output)
    sales.to_csv(args.output / "cleaned_sales.csv", index=False)

    print("\nDATA QUALITY")
    for key, value in counts.items():
        print(f"{key}: {value:,}")
    print("\nHEADLINE METRICS")
    print(f"Gross sales (positive invoice lines): {sales['Revenue'].sum():,.2f}")
    print(f"Distinct invoices: {sales['InvoiceNo'].nunique():,}")
    print(f"Distinct identified customers: {sales['CustomerID'].nunique():,}")
    print(f"Countries represented: {sales['Country'].nunique():,}")
    print(f"Outputs written to: {args.output}")


if __name__ == "__main__":
    main()
