# Power BI Dashboard Build Guide

## 1. Import tables

Run the pipeline and export first:

```bash
python projects/customer-360-lifetime-value/scripts/download_dataset.py
python projects/customer-360-lifetime-value/src/data_pipeline.py
python projects/customer-360-lifetime-value/src/build_database.py
python projects/customer-360-lifetime-value/src/export_powerbi.py
```

In Power BI Desktop, use **Get Data → Text/CSV** and import the six files from `outputs/powerbi/`:

- Customer360.csv
- Transactions.csv
- SegmentSummary.csv
- RepeatPurchaseSummary.csv
- MonthlyCohorts.csv
- RevenueConcentration.csv
- ProductPerformance.csv
- ProductAffinity.csv
- MarketBasketRules.csv

## 2. Data model

Create this relationship:

- `Customer360[CustomerID]` (one) → `Transactions[CustomerID]` (many)
- Cardinality: One-to-many
- Cross-filter direction: Single (Customer360 filters Transactions)
- Active: Yes

Keep the summary tables disconnected initially; use them for dedicated visuals or create explicit relationships only if needed. Do not create many-to-many relationships between Customer360 and Transactions.

Set data types:
- Transactions[InvoiceDate] → Date/DateTime
- Transactions[Revenue] → Decimal number
- Customer360[CustomerID] → Whole number
- Customer360[segment] → Text
- Customer360[estimated_12m_clv] → Decimal number

## 3. Add measures

Open `Customer360_Measures.dax` and create the measures in the model. If Power BI does not accept a multi-measure paste, add each measure separately using **Modeling → New measure**.

Format revenue and CLV measures as currency; rate/share measures as percentage; customer/order counts as whole numbers.

## 4. Six report pages

### Page 1 — Executive Overview
- KPI cards: Total Revenue, Total Orders, Total Customers, Average Order Value, Repeat Customer Rate
- Line chart: Monthly Revenue by Transactions[InvoiceDate] month
- Bar chart: Revenue by Customer360[segment]
- Bar chart: Top 10 Countries by Revenue
- Slicers: InvoiceDate, Country, segment

### Page 2 — Customer Segmentation
- Donut: Customers by segment
- Bar: Revenue by segment
- Matrix: segment, customers, customer share, revenue, revenue share, average order value
- Slicer: segment

### Page 3 — Customer Lifetime Value
- KPI: Estimated 12M CLV and Average Estimated 12M CLV
- Bar: Estimated CLV by segment
- Table: CustomerID, orders, revenue, estimated_12m_clv
- Sort customer table by estimated_12m_clv descending

### Page 4 — Retention & Cohorts
- Matrix: cohort_month (rows), month_number (columns), retention_rate_pct (values), formatted as percentage
- Line chart: retention_rate_pct by month_number, with cohort_month as legend
- Optional tooltip: active_customers and cohort_size
- KPI: Repeat Customer Rate
- Interpret month 0 as the cohort's first purchase month; retention is active customers in a cohort-month divided by the original cohort size.

### Page 5 — At-Risk Customers
- KPI: At-Risk Customers and At-Risk Customer Share
- Table filtered to segment = At Risk or Hibernating
- Columns: CustomerID, recency_days, orders, revenue, segment
- Sort by revenue descending to prioritize valuable customers

### Page 6 — Revenue & Customer Insights
- Pareto-style line/bar visual using CustomerID and cumulative_revenue_share
- Revenue by country
- Revenue per customer distribution
- Include a note that revenue concentration is based on observed historical revenue.

## 5. Validation before publishing

- Check Total Revenue against the sum of Transactions[Revenue].
- Check Total Orders against distinct InvoiceNo count.
- Check Total Customers against distinct CustomerID count.
- Check repeat customer rate against RepeatPurchaseSummary.csv.
- Confirm slicers filter the intended visuals.
- Do not publish fabricated results: all KPI values must come from the imported dataset.

## Scope note

The current CLV field is a transparent assumption-based baseline using a 70% retention proxy and 30% gross-margin assumption. It is not a trained CLV model or a realized future value. The cohort view includes active-customer counts, original cohort size, and cohort-size-normalized retention_rate_pct.


### Page 7 — Product & Basket Intelligence
- Add a MarketBasketRules table visual with antecedent, consequent, support_pct, confidence_pct, and lift.
- Sort association rules by lift descending; use confidence and pair invoice count as supporting context.
- KPI cards: Total Units Sold, Distinct Products, Product Revenue.
- Bar chart: Top 15 products by revenue using ProductPerformance[product_description].
- Scatter chart: ProductPerformance[customers] vs ProductPerformance[revenue], with product description as detail.
- Table: product description, orders, customers, units sold, average selling price.
- Table: ProductAffinity product pairs, shared orders, basket support, and directional confidence.
- Use a minimum shared-basket threshold when interpreting affinity; pairs are exploratory associations, not proof that one product causes another purchase.
- ProductAffinity confidence A→B is the percentage of invoices containing A that also contain B; B→A is calculated separately.


### Customer churn-risk scoring (separate model output)
After running `src/churn_model.py`, optionally import `outputs/churn/customer_churn_risk.csv` as a separate table. Use CustomerID to relate it to Customer360 only after checking uniqueness and matching coverage. Add:
- KPI: customers in High risk band.
- Bar chart: customer count by risk_band.
- Table: CustomerID, churn_risk_probability, risk_band, recency_days, orders, revenue.
- Sort by churn_risk_probability descending.

Keep model metrics in a separate card/table sourced from `churn_model_metrics.csv`. Display the snapshot date and label definition. Do not treat risk probabilities as calibrated individual guarantees; validate calibration and performance on new time periods before operational use.


### Churn model comparison
Import `outputs/churn/churn_model_comparison.csv` as a model evaluation table. Display a clustered column chart comparing average precision, ROC-AUC, and F1 by model, plus a table with accuracy, precision, recall, F1, ROC-AUC, and average precision. Use the selected model name and snapshot date from `churn_model_metrics.csv` in a subtitle or KPI. Keep the comparison metrics clearly labelled as holdout results, not production performance.


### Chronological churn validation and calibration
Import `outputs/churn/churn_temporal_metrics.csv` for the latest chronological holdout metrics, including Brier score. Import `outputs/churn/churn_calibration_curve.csv` to build a scatter/line chart with mean_predicted_probability on the X-axis and observed_churn_rate on the Y-axis. Add a 45-degree reference line if available in the report. Label the visual as a temporal holdout calibration check and display the test snapshot date. A curve near the diagonal indicates better calibration; avoid presenting the chart as proof of production reliability.
