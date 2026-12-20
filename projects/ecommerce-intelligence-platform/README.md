# E-Commerce Intelligence Platform

**Case study · Python · SQL · DuckDB · Streamlit · Power BI**

A business intelligence workflow for exploring e-commerce performance beyond headline sales. The project combines a Python ETL process, a SQL warehouse with raw/staging/star-schema layers, analytical SQL, customer segmentation and decision-support metrics.

## Business questions
- How are sales, orders and average order value changing?
- Which products and customer groups contribute most to sales?
- Which customers are at risk of becoming inactive?
- How do customer cohorts behave over time?
- What do RFM segments reveal about customer value?
- How might alternative business assumptions affect key metrics?

## Analytical components
- Data ingestion, cleaning and transformation
- SQL warehouse layers: raw, staging and dimensional/star schema
- Reusable SQL analysis and KPI definitions
- RFM segmentation and cohort analysis
- Forecasting and churn-oriented exploration
- Scenario analysis and a Streamlit interface
- Power BI reporting assets

## Reproducibility
This README documents the project architecture and analysis scope. Use the original project repository and its instructions for the executable application, data requirements and validated outputs. Do not assume datasets or a Power BI `.pbix` file are included in this lab folder.

## Interpretation
Forecasts and churn indicators are analytical estimates, not guarantees. KPI definitions, date coverage, cancelled orders, refunds and currency handling should be checked before comparing results across reports.
