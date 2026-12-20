# Supply Chain & Inventory Intelligence

**End-to-end analytics project · Python · Pandas · DuckDB · SQL · Matplotlib**

A reproducible inventory-analytics case study built to answer operational questions: where is stockout risk rising, which SKUs are tying up inventory, and how should replenishment be prioritized?

## What it does
- Generates a deterministic, clearly labelled synthetic operational dataset (daily demand, stock, lead times and purchase orders).
- Builds SKU–warehouse performance metrics.
- Calculates demand variability, days of cover, reorder flags and stockout-risk tiers.
- Produces CSV outputs and three decision-focused charts.
- Includes equivalent DuckDB SQL analysis and automated tests.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python src/run_analysis.py
python -m unittest discover -s tests -v
```

Outputs are written to `outputs/`. The data generator uses a fixed random seed, so results are reproducible.

## Key outputs
- `outputs/inventory_health.csv` — SKU/warehouse stock, demand, cover and risk tier.
- `outputs/reorder_priorities.csv` — items requiring replenishment attention.
- `outputs/monthly_demand.csv` — monthly demand trend.
- `outputs/stockout_risk.png`, `outputs/demand_trend.png`, `outputs/reorder_priorities.png` — charts.

## Business logic
- Average daily demand is calculated over the full observation window, including zero-demand days.
- Days of cover = current on-hand stock / average daily demand.
- Reorder flag = on-hand stock below average daily demand × (lead time + safety buffer).
- Risk tiers are based on days of cover relative to lead time. They are screening indicators, not guaranteed stockout forecasts.

## Data integrity and limitations
All records are synthetic and created for demonstration; they are not company or customer data. The generator intentionally includes demand variation and stock imbalances, but does not simulate every real-world factor (supplier disruption, promotions, expiry, returns or correlated demand shocks). Validate policy thresholds against actual service-level targets before operational use.

## Project structure
```
src/run_analysis.py
sql/inventory_analysis.sql
tests/test_analysis.py
outputs/                  # generated on run
requirements.txt
```
