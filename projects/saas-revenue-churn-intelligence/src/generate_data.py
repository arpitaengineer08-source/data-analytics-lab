"""Create deterministic synthetic SaaS subscription data."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "subscriptions.csv"


def generate(seed: int = 42, customers: int = 600) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    start = pd.Timestamp("2023-01-01")
    starts = start + pd.to_timedelta(rng.integers(0, 730, customers), unit="D")
    plans = rng.choice(["Starter", "Growth", "Scale"], customers, p=[0.48, 0.37, 0.15])
    prices = {"Starter": 49.0, "Growth": 149.0, "Scale": 399.0}
    segments = rng.choice(["SMB", "Mid-Market", "Enterprise"], customers, p=[0.62, 0.28, 0.10])
    # Different illustrative churn probabilities by plan; synthetic by design.
    base = np.select([plans == "Starter", plans == "Growth", plans == "Scale"], [0.30, 0.18, 0.10])
    duration_months = np.maximum(1, rng.geometric(base) + rng.integers(0, 15, customers))
    ends = [s + pd.DateOffset(months=int(m)) for s, m in zip(starts, duration_months)]
    ends = [min(e, pd.Timestamp("2025-12-31")) if rng.random() < 0.88 else pd.NaT for e in ends]
    df = pd.DataFrame({
        "customer_id": [f"C{i:04d}" for i in range(1, customers + 1)],
        "segment": segments,
        "plan": plans,
        "start_date": pd.to_datetime(starts),
        "end_date": pd.to_datetime(ends),
        "monthly_price": [prices[p] for p in plans],
    })
    return df.sort_values("customer_id").reset_index(drop=True)


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    generate().to_csv(OUT, index=False)
    print(f"Wrote {OUT}")
