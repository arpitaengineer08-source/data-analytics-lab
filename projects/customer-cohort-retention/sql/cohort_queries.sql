-- Run after cohort_analysis.py from repository root.
-- Cohort counts and retention rate by month since first purchase.
SELECT
  CohortMonth,
  CohortIndex,
  Customers,
  CohortSize,
  ROUND(100.0 * RetentionRate, 2) AS retention_pct
FROM read_csv_auto('projects/customer-cohort-retention/outputs/cohort_retention_long.csv')
ORDER BY CohortMonth, CohortIndex;

-- First-month cohort size, useful for acquisition cohort comparison.
SELECT CohortMonth, MAX(CohortSize) AS cohort_customers
FROM read_csv_auto('projects/customer-cohort-retention/outputs/cohort_retention_long.csv')
GROUP BY CohortMonth
ORDER BY CohortMonth;

-- Month-1 retention by acquisition cohort.
SELECT CohortMonth, ROUND(100.0 * MAX(CASE WHEN CohortIndex=2 THEN RetentionRate END),2) AS month_1_retention_pct
FROM read_csv_auto('projects/customer-cohort-retention/outputs/cohort_retention_long.csv')
GROUP BY CohortMonth
ORDER BY CohortMonth;
