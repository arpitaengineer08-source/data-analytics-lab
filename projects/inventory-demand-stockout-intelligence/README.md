# Inventory Demand & Stockout Intelligence

**End-to-end analytics · Python · Pandas · DuckDB · SQL**

A retail operations analytics project that combines daily demand, inventory snapshots and supplier lead times to identify replenishment priorities. It separates historical demand summaries from a simple, explicitly labelled reorder-point policy.

## Business questions
- Which SKUs contribute most to demand and sales value?
- Which products have high demand variability?
- Which products are below their reorder point?
- How much estimated demand is exposed to stockout risk during supplier lead time?
- Which suppliers and categories need attention first?

## Reproduce
```bash
pip install -r requirements.txt
python src/generate_data.py
python src/analyze.py
python -m unittest discover -s tests -v
```

The deterministic generator writes synthetic product, daily-demand and inventory data. Outputs are saved in `outputs/`. Synthetic records are for demonstrating the workflow, not claims about a real retailer.

## Method
Average daily demand and its sample standard deviation are calculated per SKU. The illustrative reorder point is:
`average_daily_demand × lead_time_days + z × daily_demand_std × sqrt(lead_time_days)`.
The default z value is 1.65 (an approximate 95% one-sided service factor under a normal-demand assumption). This is a planning heuristic, not a validated optimal policy.

## Files
- `src/generate_data.py` — deterministic synthetic data
- `src/analyze.py` — demand variability, reorder point and risk ranking
- `sql/inventory_queries.sql` — DuckDB analysis queries
- `tests/` — calculation checks

## Limitations
The model assumes stable lead times and uses a normal approximation for safety stock. It does not model promotions, seasonality, supplier minimum order quantities, pack sizes, perishability, lost-sales substitution or capacity constraints. Validate assumptions before operational use.
