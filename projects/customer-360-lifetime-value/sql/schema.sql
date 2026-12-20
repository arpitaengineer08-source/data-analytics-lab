-- Run after generating outputs/clean_transactions.csv and customer_360.csv.
CREATE OR REPLACE TABLE clean_transactions AS
SELECT * FROM read_csv_auto('outputs/clean_transactions.csv', header = true);

CREATE OR REPLACE TABLE customer_360 AS
SELECT * FROM read_csv_auto('outputs/customer_360.csv', header = true);

CREATE OR REPLACE VIEW customer_segment_summary AS
SELECT
    segment,
    COUNT(*) AS customers,
    ROUND(SUM(revenue), 2) AS revenue,
    ROUND(AVG(revenue), 2) AS avg_customer_revenue,
    ROUND(AVG(estimated_12m_clv), 2) AS avg_estimated_12m_clv
FROM customer_360
GROUP BY segment;

CREATE OR REPLACE VIEW repeat_purchase_summary AS
SELECT
    COUNT(*) AS total_customers,
    COUNT(*) FILTER (WHERE orders >= 2) AS repeat_customers,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE orders >= 2) / NULLIF(COUNT(*), 0), 2
    ) AS repeat_customer_rate_pct
FROM customer_360;
