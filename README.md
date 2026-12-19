# Data Analytics Lab

**Portfolio repository for Data Analytics, Business Intelligence and applied Data Science.**

Practical work in data cleaning, exploratory analysis, Python, SQL, visualization, dashboard design and business recommendations.

## Featured case studies

### 01 · [Retail Sales Performance Analysis](projects/retail-sales-performance/README.md)
An end-to-end UCI Online Retail analysis with reproducible Python cleaning, SQL business queries, RFM customer segmentation, Power BI starter assets and a static companion dashboard.

![Retail executive overview](projects/retail-sales-performance/assets/executive-overview.svg)

![Monthly sales trend](projects/retail-sales-performance/assets/monthly-sales.svg)

![RFM customer segments](projects/retail-sales-performance/assets/customer-segments.svg)

**Key validated metrics:** 541,909 source rows; 524,878 positive-sales lines; £10.64M positive-line gross sales; 19,960 invoices; 4,338 identified customers.

### 02 · [Customer Cohort Retention Analysis](projects/customer-cohort-retention/README.md)
A complementary Python and SQL case study measuring monthly customer retention by first-purchase cohort, with a retention matrix, heatmap and unit-tested cohort calculations.

## Skills demonstrated
Python · SQL · Pandas · DuckDB · Excel · Power BI · EDA · Data Visualization · Customer Segmentation · Cohort Analysis · Business Intelligence

## Reproducibility
The CI workflow downloads the original UCI workbook in a clean GitHub Actions runner, executes both analysis pipelines and runs automated tests. Raw source data is not committed. See each project README for methodology, setup and limitations.

*Note: the retail project currently includes static SVG portfolio visuals. An animated GIF demo and native Power BI PBIX file are not included.*
