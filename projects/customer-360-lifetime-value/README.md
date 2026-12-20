# Customer 360 & Lifetime Value Analytics

**Customer intelligence case study · Python · SQL · DuckDB · Power BI**

A customer-level analytics project that combines transaction history, RFM segmentation, repeat-purchase behaviour, customer lifetime value (CLV), and retention signals into one decision-support layer.

This project extends the repository's existing cohort-retention analysis: instead of focusing only on cohort-level retention, it builds a unified customer profile and connects customer behaviour to revenue contribution and actionable business segments.

## Business objectives

- Identify the customers contributing the most revenue and repeat purchases.
- Segment customers using Recency, Frequency, and Monetary (RFM) scores.
- Estimate historical and forward-looking customer lifetime value with clearly stated assumptions.
- Measure repeat-purchase rate, purchase frequency, average order value, and customer lifespan.
- Highlight customers showing inactivity or declining purchase behaviour.
- Translate findings into targeted retention and revenue-growth recommendations.

## Key business questions

1. What are total revenue, unique customers, orders, and average order value?
2. What percentage of customers make more than one purchase?
3. Which customer segments contribute the largest share of revenue?
4. How concentrated is revenue among the highest-value customers?
5. Which customers are at risk based on recency and prior purchase behaviour?
6. How does customer value vary by country and acquisition period?
7. What is the estimated CLV under different purchase-frequency and retention assumptions?

## Planned analytical workflow

1. **Data quality:** validate invoice dates, customer IDs, quantities, unit prices, cancellations, and duplicate transactions.
2. **Customer 360 table:** aggregate transaction-level records into one row per customer with first/last purchase, orders, units, revenue, average order value, and purchase frequency.
3. **RFM segmentation:** calculate recency, frequency, and monetary metrics; assign reproducible quantile-based scores and business-readable segment labels.
4. **CLV analysis:** calculate historical customer value and a transparent predictive CLV baseline. Document the time horizon, margin assumption, and retention assumptions; avoid presenting estimates as observed revenue.
5. **SQL layer:** create reusable DuckDB tables/views and answer business questions with window functions, CTEs, and aggregations.
6. **Dashboard:** build an interactive Power BI report with executive KPIs, segment performance, customer value distribution, retention signals, and country/product drilldowns.
7. **Recommendations:** propose segment-specific actions and quantify the customer/revenue opportunity where the data supports it.

## Planned dashboard pages

- Executive Overview
- Customer Segmentation (RFM)
- Lifetime Value & Revenue Concentration
- Repeat Purchase & Retention
- At-Risk Customers
- Geography & Product Insights

## Technology

- Python: Pandas, NumPy, Matplotlib/Seaborn
- SQL: DuckDB, CTEs, window functions
- BI: Power BI
- Quality: pytest, data validation, documented metric definitions

## Repository structure

```text
customer-360-lifetime-value/
├── data/
│   ├── raw/                 # downloaded source data (not committed)
│   └── processed/
├── notebooks/
├── src/
│   ├── data_cleaning.py
│   ├── customer_features.py
│   ├── rfm_segmentation.py
│   └── clv_analysis.py
├── sql/
│   ├── schema.sql
│   └── customer_analysis.sql
├── outputs/
├── powerbi/
├── tests/
├── requirements.txt
└── README.md
```

## Data and reproducibility

The implementation will use a documented public transaction dataset with customer identifiers and invoice-level purchase history. Raw data will not be committed. The README and scripts will document the exact source, download steps, data dictionary, cleaning rules, and reproducible commands.

## Metric definitions

- **Revenue:** sum of valid quantity × unit price, excluding cancelled/invalid transactions.
- **AOV:** revenue divided by distinct valid invoices.
- **Repeat customer rate:** customers with at least two valid invoices divided by customers with at least one valid invoice.
- **Recency:** days between the analysis snapshot date and a customer's latest valid purchase.
- **Frequency:** distinct valid invoices per customer.
- **Monetary:** total valid customer revenue.
- **Historical value:** observed cumulative revenue per customer within the available dataset window.
- **Predictive CLV:** an estimate based on explicitly documented purchase, retention, horizon, and margin assumptions.

## Status

[ ] Data source and data dictionary documented  
[ ] Cleaning and validation pipeline  
[ ] Customer 360 feature table  
[ ] RFM segmentation  
[ ] Historical and predictive CLV baseline  
[ ] DuckDB schema and SQL analysis  
[ ] Power BI dashboard  
[ ] Tests and business recommendations

> No performance or business-impact numbers will be claimed until they are calculated from the implemented pipeline.
