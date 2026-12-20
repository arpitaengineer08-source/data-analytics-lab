"""Reproducible supply-chain inventory analytics demo using synthetic data."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"


def generate_data(seed: int = 42, days: int = 365):
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2025-01-01", periods=days, freq="D")
    skus = [f"SKU-{i:03d}" for i in range(1, 25)]
    warehouses = ["North", "South", "East", "West"]
    rows = []
    for sku_i, sku in enumerate(skus):
        base = 8 + (sku_i % 8) * 2.2
        for wh_i, wh in enumerate(warehouses):
            lead = int(rng.integers(3, 18))
            opening = int(rng.integers(60, 260))
            stock = opening
            for day_i, date in enumerate(dates):
                seasonal = 1 + 0.18 * np.sin(2 * np.pi * day_i / 365)
                demand = int(rng.poisson(max(1, base * seasonal * (1 + wh_i * 0.08))))
                fulfilled = min(stock, demand)
                stock -= fulfilled
                # A simple replenishment receipt cycle with variable delay.
                if day_i % max(7, lead) == 0:
                    stock += int(rng.integers(80, 220))
                rows.append((date, sku, wh, demand, fulfilled, stock, lead))
    daily = pd.DataFrame(rows, columns=[
        "date", "sku", "warehouse", "demand_units", "fulfilled_units",
        "closing_stock", "lead_time_days"
    ])
    return daily


def build_metrics(daily: pd.DataFrame) -> pd.DataFrame:
    metrics = daily.groupby(["sku", "warehouse"], as_index=False).agg(
        total_demand=("demand_units", "sum"),
        fulfilled_units=("fulfilled_units", "sum"),
        avg_daily_demand=("demand_units", "mean"),
        demand_std=("demand_units", "std"),
        current_stock=("closing_stock", "last"),
        lead_time_days=("lead_time_days", "first"),
    )
    metrics["demand_std"] = metrics["demand_std"].fillna(0)
    metrics["days_of_cover"] = np.where(
        metrics["avg_daily_demand"] > 0,
        metrics["current_stock"] / metrics["avg_daily_demand"], np.inf
    )
    metrics["reorder_point"] = (
        metrics["avg_daily_demand"] * (metrics["lead_time_days"] + 5)
    ).round().astype(int)
    metrics["reorder_flag"] = metrics["current_stock"] < metrics["reorder_point"]
    metrics["service_level_pct"] = np.where(
        metrics["total_demand"] > 0,
        100 * metrics["fulfilled_units"] / metrics["total_demand"], 100.0
    ).round(2)
    metrics["risk_tier"] = np.select(
        [metrics["days_of_cover"] < metrics["lead_time_days"],
         metrics["days_of_cover"] < metrics["lead_time_days"] + 5],
        ["High", "Medium"], default="Low"
    )
    return metrics


def run(output_dir: Path = OUT, seed: int = 42):
    output_dir.mkdir(parents=True, exist_ok=True)
    daily = generate_data(seed=seed)
    metrics = build_metrics(daily)
    priorities = metrics.loc[metrics["reorder_flag"]].sort_values(
        ["risk_tier", "days_of_cover"]
    )
    monthly = daily.assign(month=daily["date"].dt.to_period("M").astype(str)).groupby(
        "month", as_index=False
    ).agg(demand_units=("demand_units", "sum"),
          fulfilled_units=("fulfilled_units", "sum"))
    metrics.to_csv(output_dir / "inventory_health.csv", index=False)
    priorities.to_csv(output_dir / "reorder_priorities.csv", index=False)
    monthly.to_csv(output_dir / "monthly_demand.csv", index=False)

    risk = metrics["risk_tier"].value_counts().reindex(["High", "Medium", "Low"], fill_value=0)
    ax = risk.plot(kind="bar", title="Inventory positions by stockout-risk tier", ylabel="SKU-warehouse combinations")
    ax.set_xlabel("Risk tier")
    plt.tight_layout(); plt.savefig(output_dir / "stockout_risk.png", dpi=150); plt.close()
    monthly.plot(x="month", y="demand_units", kind="line", marker="o", title="Monthly demand trend")
    plt.ylabel("Demand units"); plt.xticks(rotation=45); plt.tight_layout()
    plt.savefig(output_dir / "demand_trend.png", dpi=150); plt.close()
    priorities.head(12).sort_values("days_of_cover").plot(
        x="sku", y="days_of_cover", kind="bar", title="Top reorder priorities by days of cover",
        legend=False
    )
    plt.ylabel("Days of cover"); plt.tight_layout()
    plt.savefig(output_dir / "reorder_priorities.png", dpi=150); plt.close()
    return daily, metrics, priorities, monthly


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    daily, metrics, priorities, monthly = run(seed=args.seed)
    print(f"Generated {len(daily):,} daily records across {metrics.shape[0]} SKU-warehouse pairs.")
    print(f"Reorder flags: {len(priorities)} | High risk: {(metrics.risk_tier == 'High').sum()}")
    print(f"Outputs: {OUT}")
