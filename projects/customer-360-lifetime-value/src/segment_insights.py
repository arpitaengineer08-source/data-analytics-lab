"""Profile RFM segments and produce actionable customer-risk outputs."""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


SEGMENT_ACTIONS = {
    "Champions": "Protect loyalty with VIP service, early access, and relevant cross-sell offers.",
    "Loyal Customers": "Encourage higher basket value through bundles, loyalty rewards, and personalized recommendations.",
    "Potential Loyalists": "Nurture with a second-purchase incentive and recommendations based on prior baskets.",
    "At Risk": "Run targeted win-back campaigns; prioritize high-revenue customers for personal outreach.",
    "Hibernating": "Use low-cost reactivation tests and suppress repeated discounts when engagement stays low.",
}


def build_segment_profiles(customers: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    required = {
        "CustomerID", "segment", "orders", "revenue", "recency_days",
        "avg_order_value", "estimated_12m_clv",
    }
    missing = required.difference(customers.columns)
    if missing:
        raise ValueError(f"Customer table missing columns: {sorted(missing)}")
    if customers.empty:
        raise ValueError("Customer table is empty.")

    total_revenue = customers["revenue"].sum()
    profiles = customers.groupby("segment", as_index=False).agg(
        customers=("CustomerID", "nunique"),
        revenue=("revenue", "sum"),
        average_revenue_per_customer=("revenue", "mean"),
        median_revenue_per_customer=("revenue", "median"),
        average_orders=("orders", "mean"),
        average_recency_days=("recency_days", "mean"),
        average_order_value=("avg_order_value", "mean"),
        average_estimated_12m_clv=("estimated_12m_clv", "mean"),
    )
    profiles["customer_share_pct"] = 100 * profiles["customers"] / len(customers)
    profiles["revenue_share_pct"] = 100 * profiles["revenue"] / total_revenue
    profiles["recommended_action"] = profiles["segment"].map(SEGMENT_ACTIONS).fillna(
        "Review segment behaviour and test a targeted retention or growth action."
    )
    profiles = profiles.sort_values("revenue", ascending=False).reset_index(drop=True)

    risk = customers.loc[
        customers["segment"].isin(["At Risk", "Hibernating"])
    ].copy()
    risk["priority_score"] = (
        risk["revenue"].rank(pct=True) * 0.6
        + risk["orders"].rank(pct=True) * 0.2
        + risk["recency_days"].rank(pct=True) * 0.2
    )
    risk = risk.sort_values("priority_score", ascending=False)
    return profiles, risk


def run(customers_path: str | Path, output_dir: str | Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    customers = pd.read_csv(customers_path)
    profiles, risk = build_segment_profiles(customers)
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    profiles.to_csv(output / "segment_profiles.csv", index=False)
    risk.to_csv(output / "at_risk_customers.csv", index=False)
    return profiles, risk


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--customers",
        default="projects/customer-360-lifetime-value/outputs/customer_360.csv",
    )
    parser.add_argument(
        "--output-dir",
        default="projects/customer-360-lifetime-value/outputs/segmentation",
    )
    args = parser.parse_args()
    profiles, risk = run(args.customers, args.output_dir)
    print("Segment profiles:")
    print(profiles.to_string(index=False))
    print(f"\nCustomers flagged for retention review: {len(risk):,}")


if __name__ == "__main__":
    main()
