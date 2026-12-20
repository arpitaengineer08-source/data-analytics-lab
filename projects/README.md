# Projects

Analytics portfolio spanning business intelligence, product analytics, operational analytics and public-data research.

| Project | Business problem | Stack | Data / status |
|---|---|---|---|
| [Global Development & Digital Economy](global-development-indicators/README.md) | Compare economic and digital indicators across countries | Python, Pandas, SQL, DuckDB, Streamlit | World Bank public API; fetch required |
| [SaaS Revenue & Churn Intelligence](saas-revenue-churn-intelligence/README.md) | MRR, ARR run-rate, customer churn and cohort retention | Python, Pandas, SQL, DuckDB, Streamlit | Synthetic; tests and analysis passed in CI |
| [Inventory Demand & Stockout Intelligence](inventory-demand-stockout-intelligence/README.md) | Demand variability, reorder points and replenishment risk | Python, Pandas, SQL, DuckDB, Streamlit | Synthetic; tests and analysis passed in CI |
| [Marketing Campaign Performance & Incrementality](marketing-campaign-incrementality/README.md) | Channel efficiency, CPA, ROAS and randomized conversion lift | Python, Pandas, SciPy, SQL, Streamlit | Synthetic; tests and analysis passed in CI |
| [Retail Sales Performance](retail-sales-performance/README.md) | Sales KPIs, product/country analysis and RFM | Python, Pandas, DuckDB, SQL | Existing case study |
| [Customer Cohort Retention](customer-cohort-retention/README.md) | Acquisition cohorts and repeat-customer retention | Python, Pandas, SQL | Existing case study |
| [Customer 360 & Lifetime Value Analytics](customer-360-lifetime-value/README.md) | Unified customer profiles, RFM segments, CLV and retention opportunities | Python, Pandas, DuckDB, SQL, Power BI | Project blueprint; implementation planned |
| [FinOpsFlow — Cloud Cost Analytics](finops-cloud-cost-analysis/README.md) | Cloud spend by provider, service and month | Parquet, DuckDB, SQL | Documented workflow and SQL |
| [PhonePe Pulse — Transaction Analytics](phonepe-pulse-transaction-analysis/README.md) | Digital payment trends across states and quarters | Python, SQL, EDA | Documented workflow and SQL |
| [Bellabeat — Fitness Usage Analysis](bellabeat-fitness-usage-analysis/README.md) | Wearable activity and sleep patterns | Python, SQL, visualization | Documented workflow and SQL |
| [E-Commerce Intelligence Platform](ecommerce-intelligence-platform/README.md) | Warehouse, customer analytics, churn and scenarios | Python, SQL, DuckDB, Streamlit, Power BI | Architecture and analysis overview |

## Standards

Every project should state its data provenance, business questions, metric definitions, reproducibility steps and analytical limitations. Synthetic data is labelled as synthetic; public-data projects link to their source. Automated checks validate core transformations.
