# Customer Cohort Retention Analysis

**Case study 02 · Python · Pandas · SQL · Retention Analytics**

A second analytical view of the UCI Online Retail dataset focused on customer repeat behaviour. It assigns each identified customer to their first-purchase month, measures monthly active-customer retention, and creates a cohort heatmap.

## Questions answered
- How many customers were acquired in each month?
- What share of each cohort returns in later months?
- How does retention decay across months since first purchase?
- Which acquisition cohorts show stronger repeat behaviour?

## Reproduce
From repository root, after downloading the UCI Online Retail workbook to `data/Online Retail.xlsx`:

```bash
pip install -r projects/retail-sales-performance/requirements.txt
python projects/customer-cohort-retention/src/cohort_analysis.py --input "data/Online Retail.xlsx"
python -m unittest discover -s projects/customer-cohort-retention/tests -v
```

## Outputs
- `outputs/cohort_retention_long.csv` — cohort-month counts, cohort sizes and retention rate.
- `outputs/cohort_retention_matrix.csv` — pivoted retention matrix.
- `outputs/cohort_retention_heatmap.png` — visual retention heatmap.

## SQL
Run `sql/cohort_queries.sql` with DuckDB after generating the long-format output.

## Methodology
A cohort is defined by the calendar month of a customer's first valid purchase. A customer is retained in a later month if they make at least one valid purchase in that month. Cancelled invoices, non-positive quantities/prices, invalid dates, duplicate rows and transactions without CustomerID are excluded. Retention is monthly active customer count divided by the original cohort size.

This is descriptive historical retention, not a causal estimate. The source ends on 9 December 2011, so later cohorts have fewer observable follow-up months and December 2011 is incomplete.
