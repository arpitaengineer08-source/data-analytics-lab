"""Marketing funnel and channel analytics using deterministic synthetic data."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"


def generate_data(seed: int = 24, days: int = 180):
    rng = np.random.default_rng(seed)
    channels = {
        "Organic Search": (0.075, 0.11, 0.0),
        "Paid Search": (0.10, 0.16, 850.0),
        "Social": (0.055, 0.09, 620.0),
        "Email": (0.13, 0.20, 180.0),
        "Referral": (0.09, 0.14, 250.0),
    }
    rows = []
    for day in pd.date_range("2025-01-01", periods=days, freq="D"):
        for channel, (signup_rate, purchase_rate, daily_spend) in channels.items():
            visits = int(rng.integers(250, 700))
            signups = int(rng.binomial(visits, signup_rate))
            purchases = int(rng.binomial(signups, purchase_rate))
            avg_order = float(rng.normal(68, 12))
            revenue = round(purchases * max(10, avg_order), 2)
            spend = round(daily_spend * rng.uniform(0.88, 1.12), 2)
            rows.append((day, channel, visits, signups, purchases, spend, revenue))
    return pd.DataFrame(rows, columns=[
        "date", "channel", "visits", "signups", "purchases", "spend", "revenue"
    ])


def summarize(data: pd.DataFrame):
    channel = data.groupby("channel", as_index=False).agg(
        visits=("visits", "sum"), signups=("signups", "sum"),
        purchases=("purchases", "sum"), spend=("spend", "sum"),
        revenue=("revenue", "sum")
    )
    channel["visit_to_signup_pct"] = 100 * channel["signups"] / channel["visits"]
    channel["signup_to_purchase_pct"] = np.where(
        channel["signups"] > 0, 100 * channel["purchases"] / channel["signups"], 0
    )
    channel["overall_conversion_pct"] = 100 * channel["purchases"] / channel["visits"]
    channel["cpa"] = np.where(channel["purchases"] > 0,
                              channel["spend"] / channel["purchases"], np.nan)
    channel["roas"] = np.where(channel["spend"] > 0,
                               channel["revenue"] / channel["spend"], np.nan)
    campaign = data.groupby("channel", as_index=False).agg(
        days=("date", "nunique"), visits=("visits", "sum"),
        signups=("signups", "sum"), purchases=("purchases", "sum"),
        spend=("spend", "sum"), revenue=("revenue", "sum")
    )
    funnel = pd.DataFrame([
        {"stage": "Visits", "users": int(data.visits.sum())},
        {"stage": "Signups", "users": int(data.signups.sum())},
        {"stage": "Purchases", "users": int(data.purchases.sum())},
    ])
    return channel, campaign, funnel


def run(output_dir: Path = OUT, seed: int = 24):
    output_dir.mkdir(parents=True, exist_ok=True)
    data = generate_data(seed=seed)
    channel, campaign, funnel = summarize(data)
    channel.to_csv(output_dir / "channel_performance.csv", index=False)
    campaign.to_csv(output_dir / "campaign_performance.csv", index=False)
    funnel.to_csv(output_dir / "funnel_summary.csv", index=False)
    channel.sort_values("roas").plot(x="channel", y="roas", kind="bar",
        title="Attributed ROAS by acquisition channel", legend=False)
    plt.ylabel("Revenue / spend"); plt.xticks(rotation=25, ha="right")
    plt.tight_layout(); plt.savefig(output_dir / "channel_roas.png", dpi=150); plt.close()
    funnel.plot(x="stage", y="users", kind="bar", title="Marketing funnel volume", legend=False)
    plt.ylabel("Count"); plt.xticks(rotation=0); plt.tight_layout()
    plt.savefig(output_dir / "funnel_conversion.png", dpi=150); plt.close()
    return data, channel, campaign, funnel


if __name__ == "__main__":
    data, channel, campaign, funnel = run()
    print(f"Generated {len(data):,} daily channel records.")
    print(channel[["channel", "visits", "purchases", "cpa", "roas"]].to_string(index=False))
    print(f"Outputs: {OUT}")
