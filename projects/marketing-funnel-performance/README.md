# Marketing Funnel & Channel Performance

**End-to-end analytics project · Python · Pandas · DuckDB · SQL · Matplotlib**

A reproducible marketing analytics project that tracks a synthetic customer journey from visit to purchase. It compares channel-level funnel conversion, acquisition cost and return on ad spend, and highlights where the funnel loses potential customers.

## What it does
- Generates deterministic synthetic campaign, session and purchase data.
- Calculates stage-to-stage funnel conversion and channel performance.
- Calculates cost per acquisition (CPA) and return on ad spend (ROAS).
- Builds campaign-level and channel-level output tables.
- Produces funnel and channel comparison charts.
- Includes SQL analysis and automated tests.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python src/run_analysis.py
python -m unittest discover -s tests -v
```

## Outputs
- `outputs/channel_performance.csv`
- `outputs/campaign_performance.csv`
- `outputs/funnel_summary.csv`
- `outputs/channel_roas.png`
- `outputs/funnel_conversion.png`

## Metric definitions
- Visit-to-signup conversion = signups / visits.
- Signup-to-purchase conversion = purchasers / signups.
- Overall conversion = purchasers / visits.
- CPA = campaign spend / purchasers.
- ROAS = attributed purchase revenue / campaign spend.

A zero-purchase campaign has undefined CPA; the output leaves it blank rather than dividing by zero. Revenue attribution is assumed to be deterministic in this demonstration.

## Data integrity and limitations
All data is synthetic and generated for portfolio demonstration. It is not sourced from an advertising platform and does not represent real campaign outcomes. The dataset assumes a simplified single-touch attribution model; it does not address view-through conversions, cross-device journeys, incrementality, refunds or lifetime value. Treat ROAS as an illustrative attributed metric, not causal evidence of campaign effectiveness.
