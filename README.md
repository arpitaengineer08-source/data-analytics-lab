# Data Analytics Lab

A portfolio of practical projects in **data analytics, business intelligence and applied data science**. The work focuses on turning raw data into reproducible analysis, clear visualizations and actionable business recommendations.

## Featured projects

| Project | Focus | Tools | Explore |
|---|---|---|---|
| **Retail Sales Performance** | Sales trends, data quality, SQL analysis, RFM segmentation and business recommendations | Python, Pandas, DuckDB, SQL, Power BI | [Project README](projects/retail-sales-performance/README.md) · [Findings](projects/retail-sales-performance/FINDINGS.md) · [Validation](projects/retail-sales-performance/VALIDATION.md) |
| **Customer Cohort Retention** | Monthly customer cohorts, repeat-purchase behaviour and retention analysis | Python, Pandas, SQL | [Project README](projects/customer-cohort-retention/README.md) · [SQL queries](projects/customer-cohort-retention/sql/cohort_queries.sql) |

## Retail analysis preview

The retail case study uses the UCI Online Retail dataset and includes a reproducible Python pipeline, DuckDB business queries, customer segmentation and Power BI starter assets.

![Retail executive overview](projects/retail-sales-performance/assets/executive-overview.svg)

![Monthly sales trend](projects/retail-sales-performance/assets/monthly-sales.svg)

![RFM customer segments](projects/retail-sales-performance/assets/customer-segments.svg)

[View the short project walkthrough](projects/retail-sales-performance/assets/retail-project-demo.gif).

**Selected validated metrics:** 541,909 source rows; 524,878 positive-sales lines after exact-duplicate removal and filtering; £10.64M positive-line gross sales; 19,960 invoices; 4,338 identified customers. Gross sales are not net revenue or profit. See the [methodology and limitations](projects/retail-sales-performance/README.md).

## Skills and tools

- **Analytics:** data cleaning, exploratory data analysis, KPI analysis, customer segmentation, cohort retention
- **Programming:** Python, Pandas
- **Querying and storage:** SQL, DuckDB
- **Reporting:** Power BI, Excel, data visualization
- **Engineering practices:** reproducible pipelines, automated tests, GitHub Actions

## Reproducibility

The GitHub Actions workflow downloads the original UCI workbook in a clean runner, executes both analysis pipelines and runs automated tests. Raw source data is not committed; follow each project README to download the dataset and reproduce the results.

## Repository guide

- `projects/` — project code, SQL, tests, findings and methodology
- `projects/retail-sales-performance/power-bi/` — Power Query, DAX measures, calendar table and report theme
- `projects/retail-sales-performance/dashboard/` — static companion dashboard
- `projects/retail-sales-performance/outputs/` — generated analytical summaries
- `CITATION.cff` — citation metadata

**Note:** The retail project includes static visuals and Power BI starter assets; a native Power BI `.pbix` file is not included.
