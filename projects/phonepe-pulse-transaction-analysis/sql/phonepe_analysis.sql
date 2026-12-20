-- PhonePe Pulse transaction analytics
-- Expected table: pulse_transactions
-- Columns: year, quarter, state, district, transaction_type,
--          transaction_count, transaction_amount

-- 1. National quarterly trend
SELECT year, quarter,
       SUM(transaction_count) AS transactions,
       ROUND(SUM(transaction_amount), 2) AS transaction_value
FROM pulse_transactions
GROUP BY year, quarter
ORDER BY year, quarter;

-- 2. State-wise transaction value
SELECT state,
       SUM(transaction_count) AS transactions,
       ROUND(SUM(transaction_amount), 2) AS transaction_value
FROM pulse_transactions
GROUP BY state
ORDER BY transaction_value DESC;

-- 3. Transaction category mix
SELECT transaction_type,
       SUM(transaction_count) AS transactions,
       ROUND(SUM(transaction_amount), 2) AS transaction_value
FROM pulse_transactions
GROUP BY transaction_type
ORDER BY transaction_value DESC;

-- 4. District-level activity within each state
SELECT state, district,
       SUM(transaction_count) AS transactions,
       ROUND(SUM(transaction_amount), 2) AS transaction_value
FROM pulse_transactions
GROUP BY state, district
QUALIFY ROW_NUMBER() OVER (
    PARTITION BY state ORDER BY SUM(transaction_amount) DESC
) <= 5
ORDER BY state, transaction_value DESC;

-- 5. Year-over-year value change by state (compares annual totals)
WITH annual AS (
    SELECT state, year, SUM(transaction_amount) AS annual_value
    FROM pulse_transactions
    GROUP BY state, year
)
SELECT state, year, annual_value,
       LAG(annual_value) OVER (PARTITION BY state ORDER BY year) AS prior_year_value,
       ROUND(
           100.0 * (annual_value - LAG(annual_value) OVER (PARTITION BY state ORDER BY year))
           / NULLIF(LAG(annual_value) OVER (PARTITION BY state ORDER BY year), 0), 2
       ) AS yoy_growth_pct
FROM annual
ORDER BY state, year;
