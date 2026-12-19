# Retail Sales Performance Analysis

**Portfolio case study · Python · DuckDB SQL · Power BI · Customer Analytics**

An end-to-end analysis of the UCI Online Retail transactions demonstrating data quality assessment, reproducible cleaning, exploratory analysis, SQL business questions, customer segmentation, visualization and evidence-based recommendations.

## Validated results (reproduced from original workbook)
- 541,909 source rows; 5,268 exact duplicates removed.
- 524,878 positive-sales lines retained; 11,763 rows excluded after deduplication.
- **£10,642,110.80** positive-line gross sales (not net revenue or profit).
- 19,960 distinct invoices, 4,338 identified customers and 38 countries.
- UK contributes approximately 84.6% of positive-line gross sales.
- November 2011 is the strongest observed month (£1,503,866.78); December is incomplete (data ends 9 December).

## Project visuals

![Executive KPI overview](assets/executive-overview.svg)

![Monthly sales trend](assets/monthly-sales.svg)

![Customer RFM segments](assets/customer-segments.svg)

### Animated project walkthrough

![Retail analytics demo](assets/retail-project-demo.gif)

The demo is generated automatically from the charts produced by the clean-environment analysis pipeline.

## Dataset
[UCI Machine Learning Repository — Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail). Download and extract the workbook to `data/Online Retail.xlsx` at repository root. Raw data is not committed.

## Reproduce locally
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r projects/retail-sales-performance/requirements.txt
python projects/retail-sales-performance/src/analyze_retail.py --input "data/Online Retail.xlsx"
python -m unittest discover -s projects/retail-sales-performance/tests -v
```

## Contents
- `src/analyze_retail.py` — cleaning, KPIs, RFM scoring and chart generation.
- `sql/analysis.sql` — DuckDB business queries.
- `tests/` — unit tests.
- `outputs/` — validated summary CSVs and generated assets.
- `dashboard/index.html` — static companion dashboard.
- `power-bi/` — Power Query, date table, DAX measures and theme.
- `FINDINGS.md` — insights, recommendations and limitations.
- `VALIDATION.md` — original-workbook validation evidence.

## Interpretation
Gross sales = Quantity × UnitPrice on non-cancelled positive-quantity, positive-price lines after exact duplicate removal. Returns/cancellations are excluded. 132,186 positive-sales rows lack CustomerID; RFM uses identified customers only. RFM summary: 941 Champions (£5.74M), 999 Loyal (£1.49M), 663 At Risk (£0.83M), 310 Recent Customers (£0.14M), 1,425 Others (£0.69M). Product rankings include service charges such as postage. December 2011 is partial. Findings are descriptive, not causal.

## Recommendations
Protect the UK core while testing international growth using repeat rates and fulfilment economics; test retention and win-back campaigns with RFM segments; improve CustomerID capture; separate service charges from merchandise performance.

Open `dashboard/index.html` locally for the static companion dashboard. A native PBIX file is not included; use `power-bi/README.md` to assemble the Power BI report in Power BI Desktop.
