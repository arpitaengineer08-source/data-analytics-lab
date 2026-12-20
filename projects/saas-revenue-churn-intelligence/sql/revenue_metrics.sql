-- Load data first:
-- CREATE TABLE subscriptions AS SELECT * FROM read_csv_auto('data/subscriptions.csv');

-- Active subscriptions and MRR at each month-end.
WITH months AS (
    SELECT unnest(generate_series(
        DATE '2023-01-31', DATE '2025-12-31', INTERVAL 1 MONTH
    ))::DATE AS month_end
)
SELECT
    m.month_end,
    COUNT(s.customer_id) AS active_customers,
    COALESCE(SUM(s.monthly_price), 0) AS mrr,
    COALESCE(SUM(s.monthly_price), 0) * 12 AS arr_run_rate
FROM months m
LEFT JOIN subscriptions s
  ON s.start_date <= m.month_end
 AND (s.end_date IS NULL OR s.end_date > m.month_end)
GROUP BY m.month_end
ORDER BY m.month_end;

-- MRR and customer count by segment and plan.
SELECT segment, plan,
       COUNT(*) AS subscriptions,
       SUM(monthly_price) AS monthly_recurring_revenue
FROM subscriptions
WHERE end_date IS NULL OR end_date > CURRENT_DATE
GROUP BY segment, plan
ORDER BY monthly_recurring_revenue DESC;
