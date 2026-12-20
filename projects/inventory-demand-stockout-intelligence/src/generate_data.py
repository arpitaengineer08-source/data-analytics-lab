"""Generate deterministic synthetic SKU demand and inventory data."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

def generate(seed=17, sku_count=80, days=180):
    rng = np.random.default_rng(seed)
    products = pd.DataFrame({
        "sku": [f"SKU-{i:03d}" for i in range(1, sku_count+1)],
        "category": rng.choice(["Home", "Electronics", "Beauty", "Sports"], sku_count),
        "unit_price": rng.uniform(8, 240, sku_count).round(2),
        "daily_mean_demand": rng.uniform(2, 28, sku_count).round(2),
        "lead_time_days": rng.integers(3, 22, sku_count),
        "on_hand": rng.integers(5, 420, sku_count),
    })
    dates = pd.date_range("2025-01-01", periods=days, freq="D")
    demand = []
    for p in products.itertuples():
        seasonal = 1 + 0.18*np.sin(np.arange(days)*2*np.pi/30)
        qty = rng.poisson(p.daily_mean_demand*seasonal)
        demand.extend((p.sku, d, int(q)) for d, q in zip(dates, qty))
    return products, pd.DataFrame(demand, columns=["sku","date","units_sold"])

if __name__ == "__main__":
    (ROOT/"data").mkdir(exist_ok=True)
    p, d = generate()
    p.to_csv(ROOT/"data/products.csv", index=False)
    d.to_csv(ROOT/"data/daily_demand.csv", index=False)
    print(f"Generated {len(p)} SKUs and {len(d)} SKU-days")
