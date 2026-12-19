-- Run from the repository root after executing src/analyze_retail.py.
-- DuckDB can query the generated CSV directly; no database setup is required.

-- 1. Monthly sales and order trend
SELECT
    date_trunc('month', CAST(InvoiceDate AS TIMESTAMP)) AS invoice_month,
    ROUND(SUM(Revenue), 2) AS gross_sales,
    COUNT(DISTINCT InvoiceNo) AS orders,
    COUNT(DISTINCT CustomerID) AS identified_customers
FROM read_csv_auto('projects/retail-sales-performance/outputs/cleaned_sales.csv')
GROUP BY 1
ORDER BY 1;

-- 2. Country contribution
SELECT
    Country,
    ROUND(SUM(Revenue), 2) AS gross_sales,
    COUNT(DISTINCT InvoiceNo) AS orders,
    ROUND(SUM(Revenue) / SUM(SUM(Revenue)) OVER () * 100, 2) AS sales_share_pct
FROM read_csv_auto('projects/retail-sales-performance/outputs/cleaned_sales.csv')
GROUP BY Country
ORDER BY gross_sales DESC;

-- 3. Top products by gross sales
SELECT
    StockCode,
    Description,
    SUM(Quantity) AS units_sold,
    ROUND(SUM(Revenue), 2) AS gross_sales
FROM read_csv_auto('projects/retail-sales-performance/outputs/cleaned_sales.csv')
GROUP BY StockCode, Description
ORDER BY gross_sales DESC
LIMIT 20;

-- 4. Customer-level value and purchase frequency
SELECT
    CustomerID,
    COUNT(DISTINCT InvoiceNo) AS order_frequency,
    ROUND(SUM(Revenue), 2) AS monetary_value,
    MIN(InvoiceDate) AS first_purchase,
    MAX(InvoiceDate) AS most_recent_purchase
FROM read_csv_auto('projects/retail-sales-performance/outputs/cleaned_sales.csv')
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY monetary_value DESC
LIMIT 50;

-- 5. Average order value by country
WITH order_totals AS (
    SELECT Country, InvoiceNo, SUM(Revenue) AS order_value
    FROM read_csv_auto('projects/retail-sales-performance/outputs/cleaned_sales.csv')
    GROUP BY Country, InvoiceNo
)
SELECT
    Country,
    ROUND(AVG(order_value), 2) AS average_order_value,
    COUNT(*) AS order_count
FROM order_totals
GROUP BY Country
HAVING COUNT(*) >= 10
ORDER BY average_order_value DESC;
