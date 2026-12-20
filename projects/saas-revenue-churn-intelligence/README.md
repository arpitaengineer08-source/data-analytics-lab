# SaaS Revenue & Churn Intelligence

**End-to-end analytics project · Python · Pandas · DuckDB · SQL · Streamlit**

A reproducible subscription-business analytics project that turns account and invoice-level data into recurring-revenue, retention and churn insights. It is designed around questions a revenue operations or product analytics team would ask—not just chart generation.

## Business questions
- How do MRR, ARR run-rate and paying accounts change month to month?
- What are the logo churn and revenue churn rates?
- How much revenue comes from new, expansion, contraction and churned accounts?
- Which customer segments have the highest churn?
- How does retention vary by customer start-month cohort?

## Data and transparency
The included generator creates a deterministic **synthetic** SaaS dataset with customer plans, start/end dates, monthly recurring charges and customer segments. It is not real company data and must not be represented as such. The seed is fixed so results can be reproduced.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/generate_data.py
python src/analyze.py
python -m unittest discover -s tests -v
```

The analysis writes CSV outputs under `outputs/`. Open the generated tables with DuckDB or a BI tool. To inspect SQL metrics, load `data/subscriptions.csv` into DuckDB as `subscriptions` and run `sql/revenue_metrics.sql`.

## Metric definitions
- **MRR:** sum of monthly recurring charges for subscriptions active at month end.
- **ARR run-rate:** month-end MRR × 12; not recognized annual revenue.
- **Logo churn:** customers active at the previous month-end but inactive at the current month-end, divided by previous-month active customers.
- **Gross revenue churn:** lost MRR from churned customers divided by previous-month MRR. Contraction is reported separately.
- **Cohort retention:** share of customers in a start-month cohort still active at each month-end.

## Project structure
- `src/generate_data.py` — deterministic dataset generator
- `src/analyze.py` — KPI, movement and cohort calculations
- `sql/revenue_metrics.sql` — DuckDB query examples
- `tests/` — automated checks for core metric behaviour
- `outputs/` — generated results (created locally)

## Caveats
This is a portfolio simulation, not a forecasting model or causal churn study. Synthetic customer behaviour is illustrative. Real subscription data needs explicit treatment of pauses, trials, refunds, taxes, currencies, mid-cycle changes and billing failures.
