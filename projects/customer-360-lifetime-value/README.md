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
- Identify frequently co-purchased products using support, confidence, and lift.
- Predict customer inactivity risk using a time-ordered observation/label window and a holdout classifier.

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
7. **Market basket analysis:** mine directed product association rules and rank opportunities using support, confidence, and lift.
8. **Churn prediction:** compare Logistic Regression, Random Forest, and HistGradientBoosting on the same stratified holdout; select the model using average precision, with ROC-AUC and F1 as tie-breakers.
9. **Recommendations:** propose segment-specific actions and quantify the customer/revenue opportunity where the data supports it.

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

**Source:** [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail), a public invoice-line transaction dataset. Raw data is downloaded locally and excluded from Git. The downloader uses the official UCI archive.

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
[ ] Churn model comparison and holdout evaluation

> No performance or business-impact numbers will be claimed until they are calculated from the implemented pipeline.


## Power BI implementation assets

The `powerbi/` folder contains the DAX measures and the step-by-step data-model and six-page report build guide. See [Power BI Dashboard Build Guide](powerbi/README.md) and [DAX Measures](powerbi/Customer360_Measures.dax).

**Status:** Power BI-ready CSV export, DAX measure definitions, and report specification are committed. The actual Power BI Desktop `.pbix` file still needs to be built and validated.


## Market basket analysis

Run the association-rule module after creating the cleaned transaction export:

```bash
python projects/customer-360-lifetime-value/src/market_basket.py \
  --transactions projects/customer-360-lifetime-value/outputs/clean_transactions.csv \
  --output projects/customer-360-lifetime-value/outputs/market_basket/association_rules.csv \
  --min-support-count 2 \
  --min-confidence 0.10
```

The module deduplicates each product within an invoice and produces directed A→B rules with pair invoice count, support, confidence, and lift. The default minimum support is two invoices and minimum confidence is 10%; tune these thresholds for the dataset and business use case. A lift above 1 indicates the consequent occurs more often with the antecedent than its overall baseline rate, but association does not establish causation.


## Churn-risk modelling

Run after generating `outputs/clean_transactions.csv`:

```bash
python projects/customer-360-lifetime-value/src/churn_model.py \
  --transactions projects/customer-360-lifetime-value/outputs/clean_transactions.csv \
  --output-dir projects/customer-360-lifetime-value/outputs/churn
```

The baseline uses a 180-day observation window and a following 90-day prediction window. Customers with no valid invoice in the prediction window are labelled churned. Features are computed only from the observation window to avoid using future behaviour as model input. A stratified holdout set is evaluated with precision, recall, F1, ROC-AUC, average precision, and a confusion matrix.

Outputs include the labelled training dataset, customer-level churn probabilities and risk bands, holdout metrics, and a serialized model. This is a historical inactivity proxy, not a guaranteed prediction of permanent churn. The model must be evaluated on the actual dataset before its performance is reported.


### Churn model comparison and explainability
The pipeline compares Logistic Regression, Random Forest, and HistGradientBoosting on one stratified holdout. It selects the model with the highest average precision; ROC-AUC and F1 are tie-breakers. All candidates use the same train/test split and feature set. The selected estimator is used to score customers. Global permutation importance is measured using average precision on the holdout set and is model-agnostic. Negative importance can occur when a feature adds noise or the holdout sample is small. Outputs: `churn_model_comparison.csv` and `churn_feature_importance.csv`. The earlier customer-level logistic-regression coefficient explanation is no longer generated because the selected model may be non-linear; do not interpret feature importance as causal impact.


### Churn model comparison outputs

The model run produces `churn_model_comparison.csv`, containing accuracy, precision, recall, F1, ROC-AUC, and average precision for all three candidates. `churn_model_metrics.csv` records the selected model and its holdout metrics. The comparison uses a single holdout for an initial baseline, so results can vary with the split and should not be treated as final model selection. For stronger validation, use time-based validation across multiple snapshots and check probability calibration before operational use.
