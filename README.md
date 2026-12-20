# Data Analytics Lab

A portfolio of practical projects in **data analytics, business intelligence and applied data science**. Projects emphasize business questions, reproducible Python workflows, SQL analysis, metric definitions, tests and decision-ready reporting.

## New end-to-end builds

| Project | What it answers | Tools | Explore |
|---|---|---|---|
| **Global Development & Digital Economy** | Real World Bank data: GDP per capita, internet adoption, population and unemployment | Python, Pandas, SQL, DuckDB, Streamlit | [Project](projects/global-development-indicators/README.md) · [Data fetch](projects/global-development-indicators/src/fetch_data.py) · [Dashboard](projects/global-development-indicators/app.py) |
| **SaaS Revenue & Churn Intelligence** | MRR, ARR run-rate, logo/revenue churn and cohort retention | Python, Pandas, SQL, DuckDB, Streamlit | [Project](projects/saas-revenue-churn-intelligence/README.md) · [Dashboard](projects/saas-revenue-churn-intelligence/app.py) |
| **Inventory Demand & Stockout Intelligence** | Demand variability, reorder points and replenishment risk | Python, Pandas, SQL, DuckDB, Streamlit | [Project](projects/inventory-demand-stockout-intelligence/README.md) · [Dashboard](projects/inventory-demand-stockout-intelligence/app.py) |
| **Marketing Campaign Performance & Incrementality** | Channel CPA/ROAS and randomized experiment lift | Python, Pandas, SciPy, SQL, Streamlit | [Project](projects/marketing-campaign-incrementality/README.md) · [Dashboard](projects/marketing-campaign-incrementality/app.py) |
| **Customer 360 & Lifetime Value Analytics** | RFM segmentation, customer lifetime value assumptions, repeat purchase, market-basket associations and churn-risk modelling | Python, Pandas, SQL, DuckDB, scikit-learn, Power BI | [Project](projects/customer-360-lifetime-value/README.md) · [Power BI guide](projects/customer-360-lifetime-value/powerbi/README.md) · [Churn model](projects/customer-360-lifetime-value/src/churn_model.py) |

The SaaS, inventory and campaign projects use deterministic synthetic data. The global indicators project fetches public country-year observations from the World Bank API. Customer 360 uses the public UCI Online Retail transaction dataset. Each project documents its data source, assumptions and limitations.

## Existing case studies

- [Retail Sales Performance](projects/retail-sales-performance/README.md) — sales KPIs, RFM and SQL analysis.
- [Customer Cohort Retention](projects/customer-cohort-retention/README.md) — customer cohorts and repeat-purchase behaviour.
- [FinOpsFlow — Cloud Cost Analytics](projects/finops-cloud-cost-analysis/README.md) — cloud expenditure by provider and service.
- [PhonePe Pulse — Transaction Analytics](projects/phonepe-pulse-transaction-analysis/README.md) — digital payment trends.
- [Bellabeat — Fitness Usage Analysis](projects/bellabeat-fitness-usage-analysis/README.md) — wearable activity and sleep.
- [E-Commerce Intelligence Platform](projects/ecommerce-intelligence-platform/README.md) — warehouse, customer analytics and BI.

## Retail analysis preview

![Retail executive overview](projects/retail-sales-performance/assets/executive-overview.svg)

![Monthly sales trend](projects/retail-sales-performance/assets/monthly-sales.svg)

![RFM customer segments](projects/retail-sales-performance/assets/customer-segments.svg)

[View the short project walkthrough](projects/retail-sales-performance/assets/retail-project-demo.gif).

**Selected validated metrics:** 541,909 source rows; 524,878 positive-sales lines after exact-duplicate removal and filtering; £10.64M positive-line gross sales; 19,960 invoices; 4,338 identified customers. Gross sales are not net revenue or profit. See the [methodology](projects/retail-sales-performance/README.md).

## Core skills

Python · Pandas · SQL · DuckDB · Parquet · Power BI · Excel · Streamlit · EDA · KPI design · Revenue analytics · Experiment analysis · Inventory analytics · Customer segmentation · Cohort analysis · Data visualization · Automated testing

## Reproducibility

Follow each project README for setup and execution. Synthetic data is generated locally. The World Bank project downloads its observations from the public API; the downloaded snapshot is not committed. Do not interpret synthetic outputs as real company performance.
