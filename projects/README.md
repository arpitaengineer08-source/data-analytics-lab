# Projects

End-to-end analytics portfolio. New projects include reproducible synthetic data generators, Python analysis, SQL, tests and explicit methodology/limitations.

| Project | Business problem | Stack | Status |
|---|---|---|---|
| [SaaS Revenue & Churn Intelligence](saas-revenue-churn-intelligence/README.md) | MRR, ARR run-rate, customer churn and cohort retention | Python, Pandas, SQL, DuckDB | Runnable project scaffold |
| [Inventory Demand & Stockout Intelligence](inventory-demand-stockout-intelligence/README.md) | Demand variability, reorder points and replenishment risk | Python, Pandas, SQL, DuckDB | Runnable project scaffold |
| [Marketing Campaign Performance & Incrementality](marketing-campaign-incrementality/README.md) | Channel efficiency, CPA, ROAS and randomized conversion lift | Python, Pandas, SciPy, SQL | Runnable project scaffold |
| [Retail Sales Performance](retail-sales-performance/README.md) | Sales KPIs, product/country analysis and RFM | Python, Pandas, DuckDB, SQL | Existing case study |
| [Customer Cohort Retention](customer-cohort-retention/README.md) | Acquisition cohorts and repeat-customer retention | Python, Pandas, SQL | Existing case study |
| [FinOpsFlow — Cloud Cost Analytics](finops-cloud-cost-analysis/README.md) | Cloud spend by provider, service and month | Parquet, DuckDB, SQL | Documented workflow and SQL |
| [PhonePe Pulse — Transaction Analytics](phonepe-pulse-transaction-analysis/README.md) | Digital payment trends across states and quarters | Python, SQL, EDA | Documented workflow and SQL |
| [Bellabeat — Fitness Usage Analysis](bellabeat-fitness-usage-analysis/README.md) | Wearable activity and sleep patterns | Python, SQL, visualization | Documented workflow and SQL |
| [E-Commerce Intelligence Platform](ecommerce-intelligence-platform/README.md) | Warehouse, customer analytics, churn and scenarios | Python, SQL, DuckDB, Streamlit, Power BI | Architecture and analysis overview |

## New project standards

Each new project contains a deterministic synthetic data generator, an analysis pipeline, SQL queries and unit tests. Synthetic datasets are generated locally and are not committed. Results must be generated and tests run locally before claiming validated findings. Read each README for metric definitions and caveats.
