-- FinOpsFlow: Cloud Cost Analytics
-- Expected source: cloud_usage(usage_date, cloud_provider, service, cost)
-- Ensure all cost values use the same currency before aggregating.

-- 1. Total cloud expenditure
SELECT
    ROUND(SUM(cost), 2) AS total_cloud_expenditure
FROM cloud_usage;

-- 2. Provider-wise expenditure
SELECT
    cloud_provider,
    ROUND(SUM(cost), 2) AS total_expenditure,
    ROUND(100.0 * SUM(cost) / NULLIF((SELECT SUM(cost) FROM cloud_usage), 0), 2)
        AS spend_share_pct
FROM cloud_usage
GROUP BY cloud_provider
ORDER BY total_expenditure DESC;

-- 3. Service-wise expenditure
SELECT
    service,
    ROUND(SUM(cost), 2) AS total_expenditure
FROM cloud_usage
GROUP BY service
ORDER BY total_expenditure DESC;

-- 4. Monthly spend trend
SELECT
    DATE_TRUNC('month', usage_date) AS billing_month,
    ROUND(SUM(cost), 2) AS monthly_expenditure
FROM cloud_usage
GROUP BY 1
ORDER BY 1;

-- 5. Provider x service breakdown
SELECT
    cloud_provider,
    service,
    ROUND(SUM(cost), 2) AS total_expenditure
FROM cloud_usage
GROUP BY cloud_provider, service
ORDER BY total_expenditure DESC;

-- 6. Performance inspection: run with EXPLAIN ANALYZE in DuckDB
EXPLAIN ANALYZE
SELECT cloud_provider, service, SUM(cost)
FROM cloud_usage
GROUP BY cloud_provider, service;
