"""Rank inventory replenishment risk using transparent reorder-point logic."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

def build_inventory_risk(products, demand, z=1.65):
    stats = demand.groupby("sku").units_sold.agg(avg_daily_demand="mean", daily_std="std").reset_index()
    out = products.merge(stats, on="sku", how="left")
    out["daily_std"] = out.daily_std.fillna(0)
    out["safety_stock"] = z*out.daily_std*np.sqrt(out.lead_time_days)
    out["reorder_point"] = out.avg_daily_demand*out.lead_time_days + out.safety_stock
    out["estimated_lead_time_demand"] = out.avg_daily_demand*out.lead_time_days
    out["stock_cover_days"] = out.on_hand / out.avg_daily_demand.replace(0, np.nan)
    out["stockout_risk"] = np.where(out.on_hand <= out.reorder_point, "Replenishment due", "Stock above reorder point")
    out["estimated_shortfall_units"] = np.maximum(0, np.ceil(out.reorder_point-out.on_hand))
    return out.sort_values(["estimated_shortfall_units","avg_daily_demand"], ascending=False)

def run():
    products = pd.read_csv(ROOT/"data/products.csv")
    demand = pd.read_csv(ROOT/"data/daily_demand.csv", parse_dates=["date"])
    result = build_inventory_risk(products, demand)
    (ROOT/"outputs").mkdir(exist_ok=True)
    result.to_csv(ROOT/"outputs/inventory_risk.csv", index=False)
    result.groupby("category", as_index=False).agg(
        sku_count=("sku","count"), reorder_due=("estimated_shortfall_units", lambda s: int((s>0).sum())),
        total_shortfall_units=("estimated_shortfall_units","sum")
    ).to_csv(ROOT/"outputs/category_risk_summary.csv", index=False)
    print(result.head(10).to_string(index=False))

if __name__ == "__main__":
    run()
